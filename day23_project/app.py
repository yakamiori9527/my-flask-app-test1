from flask import Flask, render_template, request

app = Flask(__name__)

# 一个路由，同时处理“看页面(GET)”和“交数据(POST)”
@app.route('/', methods=['GET', 'POST'])
def gatekeeper():
    # 1. 如果用户点了“提交”按钮 (POST)
    if request.method == 'POST':
        # 获取表单数据
        # request.form 就像一个字典
        user_code = request.form.get('code_name')
        user_key = request.form.get('secret_key')

        # 核心逻辑检查
        if user_key == "123456":
            # 密码正确，带他去秘密基地
            return render_template("secret.html", name=user_code)
        else:
            # 密码错误，直接返回一段警告文字
            return "<h1 style='color:red'>🚨 警告：口令错误！已记录你的IP。</h1><a href='/'>重试</a>"

    # 2. 如果用户只是刚打开网页 (GET)
    return render_template("login.html")

if __name__ == '__main__':
    app.run(debug=True, port=5000)