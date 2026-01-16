import time

def focus_timer(minutes):
    # 把分钟转换成秒
    seconds = minutes * 60
    
    print(f"⏰ 专注模式开启！将在 {minutes} 分钟后提醒你。")
    print("--------------------------------")

    # 倒计时循环
    while seconds > 0:
        # divmod 是 Python 内置函数，同时算出商和余数
        # mins = seconds // 60, secs = seconds % 60
        mins, secs = divmod(seconds, 60)
        
        # 格式化时间：{:02d} 意思是如果不满2位，自动补0 (比如 5 变成 05)
        time_format = "{:02d}:{:02d}".format(mins, secs)
        
        # 打印倒计时
        # end="\r" 是个高级写法：让光标回到行首，而不是换行
        # 这样看起来就像数字在原地跳动，而不是刷屏
        print(f"⏳ 剩余时间: {time_format}", end="\r")
        
        # 让程序暂停 1 秒
        time.sleep(1)
        
        # 秒数减 1
        seconds -= 1

    print("\n--------------------------------")
    print("🎉 时间到！休息一下吧！")
    # 这里可以加个声音提示（print只是模拟）
    print("🔔 叮叮叮！叮叮叮！")

# --- 主程序 ---
try:
    user_input = int(input("你想专注几分钟？(例如 25): "))
    focus_timer(user_input)
except ValueError:
    print("❌ 请输入整数！")
except KeyboardInterrupt:
    # 这是一个新概念：如果你按 Ctrl+C 强行停止，会触发这个
    print("\n🛑 计时器已手动停止。")