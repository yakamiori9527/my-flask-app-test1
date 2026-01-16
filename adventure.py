print("=== 欢迎来到骷髅岛 ===")
print("你的任务是找到传说中的海盗宝藏。")

# --- 第一关 ---
# .lower() 的作用：把用户输入的 "Left", "LEFT", "left" 都变成小写 "left"，方便判断
choice1 = input('你来到了一个十字路口。你想往左走(left)还是往右走(right)? \n').lower()

if choice1 == "left":
    # --- 第二关 (嵌套 If) ---
    # 只有第一关选对了，才会进入这里
    print("你安全走到码头。")
    choice2 = input('前面有一条河。你是想游泳(swim)过去，还是等待(wait)船来? \n').lower()
    
    if choice2 == "wait":
        # --- 第三关 ---
        print("船来了，把你载到了对岸的神秘屋子前。")
        choice3 = input('屋子有三扇门：红(red)、黄(yellow)、蓝(blue)。你开哪扇? \n').lower()
        
        if choice3 == "yellow":
            print("🎉 恭喜！你发现了满屋子的黄金！你赢了！")
        elif choice3 == "red":
            print("🔥 哎呀！是一屋子火，你被烧死了。Game Over.")
        elif choice3 == "blue":
            print("🐺 哎呀！是一屋子狼，你被吃掉了。Game Over.")
        else:
            print("🚪 门打不开，你被困死在门口。Game Over.")
            
    else:
        print("🐊 你跳进河里，被一群鳄鱼吃掉了。Game Over.")

else:
    print("🕳️ 你往右走，掉进了一个无底洞。Game Over.")