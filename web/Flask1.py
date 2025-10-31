from os import name
from flask import Flask , render_template  # 导入Flask库

app = Flask(__name__)  # 创建一个Flask应用实例

@app.route('/')  # 定义路由
def index():  # 定义路由处理函数
    
    name = "张三",
    age = 18,
    gender = '女'
    
    return render_template('index.html', name=name, age=age, gender=gender)  # 返回字符串


if __name__ == '__main__':  # 判断当前模块是否为主模块
    app.run(debug=True)  # 如果为主模块，则运行应用

