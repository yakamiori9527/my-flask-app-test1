# --- 步骤 1: 获取原始数据 ---
print("=== AA制小费计算器 ===")

# ⚠️ 注意：钱通常有小数，所以用 float() 而不是 int()
total_bill = float(input("请输入账单总额 ($): "))

# 小费通常是整数百分比，如 10, 12, 15
tip_percentage = int(input("你想给多少小费? (百分比：10, 12, or 15): "))

people_count = int(input("有多少人分摊账单?: "))

# --- 步骤 2: 核心计算 ---
# 逻辑：总金额 * (1 + 小费百分比/100)
tip_multiplier = 1 + (tip_percentage / 100) 
final_total = total_bill * tip_multiplier

# 算出人均
per_person = final_total / people_count

# --- 步骤 3: 优化结果 ---
# round(数字, 小数位数) 可以保留两位小数
per_person_result = round(per_person, 2)

# --- 步骤 4: 优雅输出 ---
# 使用 f-string 轻松搞定
print(f"每人应付金额: ${per_person_result}")