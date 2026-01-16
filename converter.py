# --- 第一部分：制造工具 (定义函数) ---

def c_to_f(celsius):
    """摄氏度转华氏度"""
    return celsius * 1.8 + 32

def m_to_ft(meters):
    """米转英尺"""
    return meters * 3.28084

def kg_to_lbs(kg):
    """千克转磅"""
    return kg * 2.20462

def jin_to_kg(jin):
    """斤转千克（1 斤 = 0.5 千克）"""
    return jin * 0.5

def check_is_number(user_input):
    """工具函数：检查输入是否合法"""
    # 简单的异常处理，防止用户输文字导致报错 (Day 9 会详解)
    try:
        float(user_input)
        return True
    except ValueError:
        return False

# --- 第二部分：主程序逻辑 ---

def main_program():
    print("=== 全能单位转换器 v1.0 ===")
    
    while True:
        print("\n你想转换什么？")
        print("1. 摄氏度 -> 华氏度")
        print("2. 米 -> 英尺")
        print("3. 千克 -> 磅")
        print("4. 斤 -> 千克")
        print("q. 退出")
        
        choice = input("请选择: ")
        
        if choice == 'q':
            print("再见！")
            break
            
        # 只要输入的不是 1,2,3,4，就跳过本次循环
        if choice not in ['1', '2', '3', '4']:
            print("❌ 选项无效")
            continue
            
        value_str = input("请输入数值: ")
        
        # 调用我们的检查工具
        if not check_is_number(value_str):
            print("❌ 必须输入数字！")
            continue
            
        value = float(value_str)
        
        # 核心：根据选择调用不同的函数
        if choice == '1':
            result = c_to_f(value)
            print(f"结果: {value}°C = {round(result, 2)}°F")
        elif choice == '2':
            result = m_to_ft(value)
            print(f"结果: {value}m = {round(result, 2)}ft")
        elif choice == '3':
            result = kg_to_lbs(value)
            print(f"结果: {value}kg = {round(result, 2)}lbs")
        elif choice == '4':
            result = jin_to_kg(value)
            print(f"结果: {value}斤 = {round(result, 2)}kg")

# --- 第三部分：启动开关 ---
# 只有直接运行这个文件时，才会执行 main_program
# 这是 Python 的标准写法，防止以后这个文件被别人引用时自动运行
if __name__ == "__main__":
    main_program()