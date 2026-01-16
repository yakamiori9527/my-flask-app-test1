import sqlite3

# --- 步骤 1: 初始化数据库 ---
print("🔌 正在连接数据库...")
# 这会在当前目录下生成一个 movies.db 文件
conn = sqlite3.connect("movies.db")
cursor = conn.cursor()

# --- 步骤 2: 建表 (Create Table) ---
# SQL 语法：
# CREATE TABLE 表名 (列名1 类型, 列名2 类型, ...)
# PRIMARY KEY 是主键，保证 ID 唯一且自动增长
create_table_sql = """
CREATE TABLE IF NOT EXISTS movie_top (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    rating REAL,
    year INTEGER
)
"""
cursor.execute(create_table_sql)
print("✅ 数据表 movie_top 已就绪。")

# --- 步骤 3: 插入数据 (Insert) ---
# 假设这是我们爬虫爬到的数据列表
my_movies = [
    ("肖申克的救赎", 9.7, 1994),
    ("霸王别姬", 9.6, 1993),
    ("阿甘正传", 9.5, 1994),
    ("复仇者联盟4", 8.5, 2019),
    ("上海堡垒", 2.9, 2019)
]

# executemany 可以一次性插入多条，非常高效
# 这里的 (?, ?, ?) 代表三个坑位，分别填 title, rating, year
# id 不需要填，因为我们设置了 AUTOINCREMENT，它会自动变 1, 2, 3...
cursor.executemany("INSERT INTO movie_top (title, rating, year) VALUES (?, ?, ?)", my_movies)

# ⚠️ 千万别忘了 Commit！否则程序跑完数据就没了
conn.commit()
print(f"✅ 成功插入了 {len(my_movies)} 条电影数据。")

# --- 步骤 4: 查询数据 (Select) ---
print("\n🔍 查询：评分大于 9.0 的神作：")

# SQL 语法：SELECT 列名 FROM 表名 WHERE 条件
query_sql = "SELECT title, rating FROM movie_top WHERE rating > 9.0"
cursor.execute(query_sql)

# fetchall() 拿回所有结果，fetchall() 返回的是一个列表，里面是元组
results = cursor.fetchall()

for row in results:
    # row[0] 是 title, row[1] 是 rating
    print(f"🎬 {row[0]} - 评分: {row[1]}")

# --- 步骤 5: 修改/更新 (Update) ---
print("\n🔧 修正数据：有人给《上海堡垒》刷了一分...")
update_sql = "UPDATE movie_top SET rating = 3.0 WHERE title = '上海堡垒'"
cursor.execute(update_sql)
conn.commit() # 修改也要提交！

# --- 步骤 6: 关闭连接 ---
conn.close()
print("\n👋 数据库已关闭。")