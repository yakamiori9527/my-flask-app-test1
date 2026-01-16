import requests
from bs4 import BeautifulSoup
import csv # 专门处理 csv 文件的库，比手写 open() 更安全

# --- 步骤 1: 伪装与请求 ---
url = "http://quotes.toscrape.com/"
print(f"🕷️ 正在爬取: {url}")

# 伪装头 (Headers)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    # 带上“身份证”去请求
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status() # 检查状态码 200
except Exception as e:
    print(f"❌ 请求失败: {e}")
    exit() # 退出程序

# --- 步骤 2: 解析网页 ---
soup = BeautifulSoup(response.text, "html.parser")

# --- 步骤 3: 定位父级元素 ---
# 这一步很关键！不要直接找 .text 或 .author，容易乱。
# 我们先找到每一个装名言的“盒子” (div class="quote")
quote_boxes = soup.select("div.quote")

print(f"✅ 成功获取网页，发现 {len(quote_boxes)} 条名言。\n")

# 准备存数据
data_list = []

# --- 步骤 4: 循环提取 ---
for box in quote_boxes:
    # 在“盒子”内部找，而不是在全网找，这样更精准
    
    # 1. 找名言内容 (class="text")
    text = box.select_one(".text").get_text()
    
    # 2. 找作者 (class="author")
    # select_one 意思是在这个盒子里只找第一个匹配的
    author = box.select_one(".author").get_text()
    
    print(f"📝 {author}: {text[:30]}...") # 打印前30个字看看
    
    # 存入列表
    data_list.append([author, text])

# --- 步骤 5: 保存文件 ---
with open("quotes.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    # 先写表头
    writer.writerow(["作者", "名言内容"])
    # 再写数据
    writer.writerows(data_list)

print(f"\n💾 数据已保存至 quotes.csv")