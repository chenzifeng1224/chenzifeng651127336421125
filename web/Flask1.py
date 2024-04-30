from flask import Flask  # 导入Flask库

app = Flask(__name__)  # 创建一个Flask应用实例

@app.route('/index/<name>/<int:age>')  # 定义路由
def index(name,age):  # 定义路由处理函数
    # name = '汤姆'
    # return 'Hello, %s!' % name  # 返回字符串
    # age = 18
    # name = '汤姆'
    return 'Hello，%s，今年%d岁了！' % (name,age)  # 返回字符串

if __name__ == '__main__':  # 判断当前模块是否为主模块
    app.run(debug=True)  # 如果为主模块，则运行应用

