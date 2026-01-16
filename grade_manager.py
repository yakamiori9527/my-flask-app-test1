print("=== 成绩管理系统 Beta 版 ===")

# 初始化一个空字典，用来存数据
# 结构: { "学生名字": 分数 }
grades = {} 

while True:
    print("\n-----------------------")
    print("1. 录入/修改成绩")
    print("2. 查询某个学生")
    print("3. 查看全班平均分")
    print("4. 退出系统")
    
    choice = input("请选择功能 (1-4): ")

    if choice == "1":
        # --- 录入功能 ---
        name = input("请输入学生姓名: ")
        score = float(input("请输入分数: "))
        # 字典的核心写法：key = value
        grades[name] = score 
        print(f"✅ {name} 的成绩已保存。")

    elif choice == "2":
        # --- 查询功能 ---
        name = input("你要查谁的成绩?: ")
        # ⚠️ 防坑：直接查不存在的名字会报错，要先判断
        if name in grades:
            print(f"🔎 {name} 的分数是: {grades[name]}")
        else:
            print(f"❌ 查无此人: {name}")

    elif choice == "3":
        # --- 统计功能 (结合 List 和 Loop) ---
        if len(grades) > 0:
            # grades.values() 能一次性把所有分数拿出来，变成一个类似列表的东西
            all_scores = list(grades.values()) 
            
            # sum() 求和，len() 求数量
            average = sum(all_scores) / len(all_scores)
            print(f"📊 全班共有 {len(all_scores)} 人，平均分: {round(average, 1)}")
        else:
            print("⚠️ 还没有录入任何成绩。")

    elif choice == "4":
        print("程序已退出。")
        break # 跳出 While 循环
        
    else:
        print("输入无效，请重新选择。")