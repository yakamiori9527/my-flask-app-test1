from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# --- 1. 配置数据库 ---
# 告诉 Flask 数据库文件存在当前目录下的 data.db
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'data.db')
# 关闭一个不必要的警告功能
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 初始化数据库插件
db = SQLAlchemy(app)

# --- 2. 定义模型 (Model) ---
# 这就是“图纸”，告诉 Python 数据库长什么样
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # 主键 ID，自动增长
    nickname = db.Column(db.String(50))           # 昵称，最长50字
    content = db.Column(db.String(200))           # 内容，最长200字

# --- 3. 初始化数据库文件 ---
# 这一步会在硬盘上创建 data.db
# 在 Flask 2.x/3.x 中，需要用 app_context
with app.app_context():
    db.create_all()

# --- 4. 路由逻辑 ---
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # A. 获取表单数据
        user_name = request.form.get('nickname')
        user_text = request.form.get('content')

        # B. 创建一个数据对象 (ORM 的核心)
        # 我们就像创建普通 Python 对象一样，不需要写 SQL
        new_msg = Message(nickname=user_name, content=user_text)

        # C. 写入数据库
        db.session.add(new_msg)  # 把对象加入暂存区
        db.session.commit()      # 提交！这步之后才真正写入硬盘

        # D. 提交完跳回首页 (PRG模式，防止用户刷新导致重复提交)
        return redirect('/')

    # 如果是 GET 请求：查询所有留言
    # Message.query.all() 相当于 SELECT * FROM message
    all_messages = Message.query.all()
    
    return render_template('index.html', messages=all_messages)

if __name__ == '__main__':
    app.run(debug=True, port=5000)