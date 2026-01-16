import time

# 获取当前时间字符串，格式：2023-10-01 12:00
current_time = time.strftime("%Y-%m-%d %H:%M")

print(f"=== 你的专属日记本 ({current_time}) ===")
print("输入 'q' 保存并退出。")

while True:
    content = input("今天发生了什么？: ")
    
    if content == 'q':
        print("日记已保存。明天见！")
        break
    
    # --- 核心操作 ---
    # 模式选 "a" (Append)，这样以前的日记不会丢
    with open("diary.txt", "a", encoding="utf-8") as f:
        # write 不会自动换行，所以我们要手动加 \n
        f.write(f"[{current_time}] {content}\n") 
        
    print("✅ 已写入...")
