import requests
from bs4 import BeautifulSoup
import sqlite3
import time
import schedule
from concurrent.futures import ThreadPoolExecutor
import datetime

# --- 配置 ---
DB_NAME = "books_data.db"
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

# --- 1. 数据库模块 ---
def init_db():
    """初始化数据库"""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # 记录：书名、价格、抓取时间
    c.execute('''CREATE TABLE IF NOT EXISTS prices 
                 (title TEXT, price REAL, scraped_at TEXT)''')
    conn.commit()
    conn.close()

def save_to_db(data_list):
    """把一批数据存入数据库"""
    if not data_list:
        return
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # 获取当前时间
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 给每条数据加上时间戳
    rows = [(d['title'], d['price'], now) for d in data_list]
    
    c.executemany("INSERT INTO prices VALUES (?, ?, ?)", rows)
    conn.commit()
    conn.close()
    print(f"💾 已保存 {len(rows)} 条数据到数据库。")

# --- 2. 爬虫模块 (单页逻辑) ---
def scrape_page(page_num):
    """抓取单页数据的函数"""
    url = BASE_URL.format(page_num)
    print(f"🕷️ [线程] 正在抓取第 {page_num} 页...")
    
    try:
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200:
            print(f"❌ 第 {page_num} 页访问失败")
            return []
            
        soup = BeautifulSoup(resp.text, "html.parser")
        books = soup.select(".product_pod")
        
        page_data = []
        for book in books:
            title = book.select_one("h3 a")["title"]
            price_str = book.select_one(".price_color").text
            # 清洗价格：把 "£51.77" 变成数字 51.77
            price = float(price_str.replace("£", ""))
            
            page_data.append({"title": title, "price": price})
            
        return page_data
        
    except Exception as e:
        print(f"❌ 第 {page_num} 页出错: {e}")
        return []

# --- 3. 核心控制器 (多线程) ---
def job_spider():
    print(f"\n⏰ 任务开始时间: {datetime.datetime.now().strftime('%H:%M:%S')}")
    start_time = time.time()
    
    all_books = []
    
    # 开 5 个线程，同时爬取第 1 到第 5 页
    # 以前我们要写 for 循环 5 次，现在全部并发！
    with ThreadPoolExecutor(max_workers=5) as executor:
        # map 会按照顺序收集结果
        results = executor.map(scrape_page, range(1, 6))
        
        # 将结果汇总
        for res in results:
            all_books.extend(res)
            
    # 存库
    save_to_db(all_books)
    
    end_time = time.time()
    print(f"✅ 任务完成！耗时: {round(end_time - start_time, 2)} 秒")
    print("------------------------------------------")

# --- 4. 主程序 ---
if __name__ == "__main__":
    # 先初始化一次数据库
    init_db()
    
    # 立即执行一次看看效果
    job_spider()
    
    # 设定定时任务
    print("⏳ 监控系统已启动，每 60 秒运行一次...")
    schedule.every(60).seconds.do(job_spider)
    
    # 死循环，保持程序一直运行，就像挂在服务器上一样
    while True:
        schedule.run_pending()
        time.sleep(1)