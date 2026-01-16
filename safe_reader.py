import time

filename = "diary.txt"

print(f"正在尝试打开 {filename} ...")
time.sleep(1) # 假装在加载

try:
    # 尝试打开文件
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        if content == "":
            print("📖 日记本是空的，快去写点什么吧！")
        else:
            print("--- 日记内容 ---")
            print(content)
            print("----------------")

except FileNotFoundError:
    # 专门处理“文件找不到”的情况
    print(f"❌ 找不到文件: {filename}")
    print("⚙️ 系统正在为你自动创建...")
    
    # 自动创建一个空文件
    with open(filename, "w", encoding="utf-8") as f:
        f.write("") # 写个空字符
    print("✅ 初始化完成！请重新运行程序。")

except PermissionError:
    # 专门处理“没有权限”或“文件被占用”的情况
    print("🔒 无法打开文件！")
    print("请检查：1. 文件是否正在被其他程序打开？ 2. 是否有读取权限？")

except Exception as e:
    # 其他未知错误
    print(f"💥 发生意料之外的错误: {e}")

print("\n程序结束。")