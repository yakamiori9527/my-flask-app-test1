import pandas as pd

# --- 步骤 0: 准备数据 (模拟生成一个 CSV) ---
# 在实际工作中，这一步通常是直接 pd.read_csv("real_data.csv")
data = {
    "商品": ["iPhone 15", "小米手环", "PS5", "机械键盘", "Type-C线", "卫龙辣条"],
    "单价": [8000, 200, 3500, 400, 20, 5],
    "销量": [10, 500, 20, 100, 1000, 5000]
}
# 把字典变成 DataFrame
df_init = pd.DataFrame(data)
# 保存为 CSV 文件，方便假装我们要读取它
df_init.to_csv("sales_data.csv", index=False, encoding="utf-8")
print("✅ 模拟数据 sales_data.csv 已生成！\n")


# --- 步骤 1: 读取数据 ---
print("📊 开始分析报表...")
df = pd.read_csv("sales_data.csv")

# 打印前几行看看样子
print("--- 原始数据 (前 3 行) ---")
print(df.head(3))
print("-----------------------")

# --- 步骤 2: 数据清洗与计算 ---
# 需求：老板想看每种商品的“总销售额” (单价 * 销量)
# Pandas 不需要循环！直接列乘以列
df["总销售额"] = df["单价"] * df["销量"]

# --- 步骤 3: 统计分析 ---
total_revenue = df["总销售额"].sum() # 求和
avg_price = df["单价"].mean()        # 求平均
max_product = df[df["总销售额"] == df["总销售额"].max()] # 找出卖得最多的那一行

print(f"\n💰 全公司总收入: {total_revenue} 元")
print(f"🏷️ 商品平均单价: {round(avg_price, 2)} 元")

print("\n🏆 销售冠军商品:")
# max_product 依然是一个 DataFrame，我们取第一行的 '商品' 列
print(f"   {max_product.iloc[0]['商品']} (总卖出: {max_product.iloc[0]['总销售额']} 元)")

# --- 步骤 4: 筛选高价值订单 ---
# 需求：找出单价超过 1000 元的贵重物品
high_value_df = df[df["单价"] > 1000]

print("\n💎 贵重物品列表:")
print(high_value_df[["商品", "单价"]]) # 只打印这两列

# --- 步骤 5: 保存结果 ---
# 我们可以把算好结果的新表格存回硬盘
df.to_csv("sales_result.csv", index=False, encoding="utf-8-sig")
# 注意：encoding="utf-8-sig" 是为了防止 Excel 打开中文乱码
print("\n✅ 分析完成！结果已保存至 sales_result.csv")