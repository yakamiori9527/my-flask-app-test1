import pandas as pd

data = {
    "Name": ["Tony", "Alice", "Bob"],
    "Email": ["yakamiori@163.com", "yakamiori@163.com", "yakamiori@163.com"], # 测试时请改成你自己的邮箱！
    "Salary": [15000, 18000, 12000]
}

df = pd.DataFrame(data)
df.to_csv("salary_list.csv", index=False) # 为了方便，我们存 CSV，Excel 逻辑是一样的
print("✅ 模拟工资表 salary_list.csv 已生成！")