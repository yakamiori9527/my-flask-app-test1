import random  # 引入随机数工具包

print("=== 猜数字游戏 (1-100) ===")
# 电脑随机想一个数字
secret_number = random.randint(1, 100)

guess = 0 # 初始化一个变量，只要不等于 secret_number 就能进入循环
count = 0 # 记录你猜了几次
start = 1 # 记录最小的数字
end = 100 # 记录最大的数字

# 核心逻辑：只要猜的不对，就一直循环
while guess != secret_number:
    # 获取用户输入
    guess = int(input(f"请输入你的猜测({start}-{end}): "))
    count += 1 # 计数器加 1 (等同于 count = count + 1)
    
    if guess > secret_number:
        print("太大了！往下猜 ⬇️")
        end = guess  # 更新最大值
    elif guess < secret_number:
        print("太小了！往上猜 ⬆️")
        start = guess  # 更新最小值
    else:
        print(f"🎉 恭喜！你猜对了！数字就是 {secret_number}")
        print(f"你一共猜了 {count} 次。")
        # 这里其实不需要 break，因为 guess 等于 secret_number 后，
        # 循环条件不满足，自然会停止。但如果是 while True，就必须用 break。