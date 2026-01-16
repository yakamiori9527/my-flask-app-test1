import pandas as pd
import yagmail
import time

# --- 配置区 ---
# 如果你想真的发邮件，把这里改成 True，并填入你的真实信息
REAL_SEND = False 

SENDER_EMAIL = "你的邮箱@qq.com"
# 注意：这里必须填授权码，不是登录密码！
SENDER_PASSWORD = "你的授权码" 

# --- 1. 读取名单 ---
print("📊 正在读取名单...")
# 即使是 Excel，用 pd.read_excel("xxx.xlsx") 也是一样的用法
df = pd.read_csv("salary_list.csv")

# --- 2. 准备发件人 (如果开启真实发送) ---
if REAL_SEND:
    # yagmail 让连接服务器变得非常简单
    yag = yagmail.SMTP(user=SENDER_EMAIL, password=SENDER_PASSWORD, host='smtp.qq.com')

# --- 3. 循环发送 ---
# iterrows() 让我们能遍历表格的每一行
for index, row in df.iterrows():
    name = row['Name']
    email = row['Email']
    money = row['Salary']
    
    # 撰写个性化内容
    subject = f"【工资通知】{name} 的 10 月工资单"
    
    # 邮件正文 (支持 HTML 美化)
    contents = [
        f"<h2>你好，{name}：</h2>",
        f"<p>感谢你的辛勤工作。</p>",
        f"<p>你本月的实发工资为：<b style='color:red'>{money}</b> 元。</p>",
        "<hr>",
        "财务部"
    ]
    
    print(f"--------------------------------")
    print(f"📧 正在处理: {name} ({email})")
    
    if REAL_SEND:
        try:
            # 发送指令
            yag.send(to=email, subject=subject, contents=contents)
            print("✅ 发送成功！")
            # 礼貌性暂停，防止被当成垃圾邮件封号
            time.sleep(2)
        except Exception as e:
            print(f"❌ 发送失败: {e}")
    else:
        # 模拟模式：只打印内容，不真发
        print("🛠️ [模拟发送模式] 邮件内容预览:")
        print(f"标题: {subject}")
        print(f"正文: {contents[2]}") # 打印关键那一行看看

print("\n🎉 所有任务处理完毕！")