import requests
from bs4 import BeautifulSoup
import os
import time

# --- 配置区 ---
base_url = "http://books.toscrape.com/"
save_dir = "book_covers"

# 1. 创建保存图片的文件夹
os.makedirs(save_dir, exist_ok=True)
print(f"📂 下载目录已准备: {save_dir}")

# 2. 获取首页 HTML
print("🕸️ 正在获取网页源码...")
response = requests.get(base_url)
soup = BeautifulSoup(response.text, "html.parser")

# 3. 找到所有图片标签
# 分析网页发现：每本书的图片都在 <div class="image_container"> 里的 <img> 标签
imgs = soup.select("div.image_container img")
print(f"🔍 发现 {len(imgs)} 张图片，准备下载...\n")

# 4. 循环下载
for img in imgs:
    # --- A. 提取图片链接 ---
    # src 是相对路径 (例如: media/cache/2c/da/2cdad67c44b002e7ead0cc35693c0e8b.jpg)
    src = img.attrs["src"] 
    
    # 拼接成完整的 http 链接
    # 这里的 URL 拼接比较简单，直接拼就行
    full_url = base_url + src
    
    # --- B. 提取图片名字 ---
    # 我们可以用书名做文件名 (alt 属性里有书名)
    # .replace() 是为了把书名里可能导致文件系统报错的符号去掉 (如 / : *)
    book_name = img.attrs["alt"].replace("/", "_").replace(":", "-")[:20] # 只取前20个字
    filename = f"{book_name}.jpg"
    
    # 组合完整的保存路径
    file_path = os.path.join(save_dir, filename)
    
    print(f"⬇️ 正在下载: {filename} ...")
    
    try:
        # --- C. 下载图片二进制数据 ---
        img_data = requests.get(full_url, timeout=10)
        
        # --- D. 写入硬盘 ---
        with open(file_path, "wb") as f:
            f.write(img_data.content)
            
        # 礼貌性延时，防止给服务器太大压力
        time.sleep(0.5)
        
    except Exception as e:
        print(f"❌ 下载失败 {filename}: {e}")

print("\n✅ 所有图片下载完成！请去 book_covers 文件夹查看。")