from selenium import webdriver
from selenium.webdriver.chrome.options import Options

print("📡 正在尝试连接手动启动的驱动...")

# 1. 依然需要指定浏览器位置 (因为你是 144 版本)
options = Options()
# ⬇️ 替换为你真实的 Chrome 144 路径
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe" 

try:
    # 2. 关键修改：使用 Remote 而不是 Chrome
    # command_executor 就是你刚才在黑框里启动的地址
    driver = webdriver.Remote(
        command_executor='http://127.0.0.1:9515', 
        options=options
    )

    print("✅ 连接成功！")
    driver.get("https://www.baidu.com")
    print(f"📄 标题: {driver.title}")

    # 注意：这时候不要 driver.quit()，否则你的黑框服务也会关掉
    # 如果想测试完关掉，可以留着 quit
    # driver.quit() 

except Exception as e:
    print("\n❌ 连接失败，可能是网络/代理问题：")
    print(e)