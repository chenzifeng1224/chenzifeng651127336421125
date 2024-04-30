
def greet(name):
	return f'Hello, {name}!'

# PI 常量，定义圆周率π近似值
PI = 3.1415926

class Circle:
	# 初始化类，radius 接受半径传参
	def  __init__(self, radius):
		self.radius = radius

	# 定一个方法 area 用于返回圆面积
	def area(self):
		return PI * (self.radius ** 2)

# 用于测试只运行在原脚本文件，作为模块被调用时不执行该区域代码
if __name__ == '__main__':  
	print(greet('Bob'))
	print(PI)

