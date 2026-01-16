from flask import Flask
import random

app = Flask(__name__)

# --- 路由 1: 首页 ---
@app.route('/')
def index():
    # 返回一段简单的 HTML 字符串
    # 后面我们会学怎么用独立的 HTML 文件，今天先这样写
    return """
    <h1>🚀 欢迎来到 Python 控制中心</h1>
    <p>你可以尝试访问以下链接：</p>
    <ul>
        <li><a href="/hello/Tony">/hello/Tony</a> - 打个招呼</li>
        <li><a href="/lucky">/lucky</a> - 抽个幸运数字</li>
        <li><a href="/add/10/20">/add/10/20</a> - 计算加法</li>
    </ul>
    """

# --- 路由 2: 动态问候 ---
@app.route('/hello/<name>')
def say_hello(name):
    return f"<h1>你好, {name}!</h1> <p>今天也是充满希望的一天。</p>"

# --- 路由 3: 随机数 (模拟 API) ---
@app.route('/lucky')
def lucky_number():
    num = random.randint(1, 100)
    return f"<h2>🔮 你的今日幸运数字是: <span style='color:red'>{num}</span></h2>"

# --- 路由 4: 路径传参做计算 ---
# 注意：URL 里的参数默认是字符串，如果有数字运算，要记得转 int
# 或者在路由里指定类型: <int:a>
@app.route('/add/<int:a>/<int:b>')
def add_two_numbers(a, b):
    result = a + b
    return f"计算结果: {a} + {b} = <b>{result}</b>"

# --- 启动开关 ---
if __name__ == '__main__':
    # host='0.0.0.0' 代表允许局域网内的其他电脑/手机访问你
    # port=5000 是默认端口
    print("🔥 服务器已启动: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)