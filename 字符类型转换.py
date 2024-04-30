# qua = float(input('请输入价格：'))
# if qua.isdigit():
#     print ('您一共需要支付：', qua * 10)
# elif qua.replace('.','',1).isdigit():
#     print ('您一共需要支付：', qua * 10)
# else:
# print('请正确输入金额')

# try:
#     qua = int(input('请输入价格：'))
#     if qua > 0:
#         zongshu = qua * 10
#         print('您一共需要支付：',zongshu)
#     else:
#         print('请正确输入金额')
# except ValueError:
#     print('您输入的金额不合法，请重新输入')

# jiage = input('请输入')
# print (eval(jiage))  # 将字符串转换会数值类型，可用于计算，如（5+2）
# # print(jiage)  ，此种没有转换的则不能计算，则直接按原字符串输出

# num1 = 10
# num2 = 20
# num3 = 30
# print(f'求和：{num1 + num2 + num3}')
# print(f'计算幂：{num1 ** num1}')
# print(f'优先级：{(num1 + num2) * num3}') 
# print(f'整除：{num1 // num2}')

# 求梯形面积
# up = float (input('请输入梯形上底：'))   # 先将 input 输出的字符串转为浮点型
# bleow = float (input('请输入梯形下底：'))
# high = float (input('请输入梯形高底：'))
# s = (up+bleow)*high/2 # 将上面的三个变量赋值给 s
# print(f'梯形面积等于：{s}')

# 求三角形面积
# bleow = float (input('请输入三角形底边长：'))
# high = float (input('请输入三角形高：'))
# s = bleow * high / 2
# print(f'三角形面积：{s}')

#  为多个变量赋值

a,b,c = "湖北省",'黄冈市','浠水县'
print(a,b,c)

# 复合赋值运算符
# x = 30  
# x += 5 
# print(x)  

# # 复合赋值运算符
# x1 = 21
# x1 %= 2
# print(x1)

# y1 = 4
# y1 **= 4
# print(y1)

# # 比较运算符
# number1 = 30
# number2 = 20
# print(number1 > number2) # 比较运算符，只输出bool值
# print(number1 == number2)  # “等于”比较运算符
# print(number2 != number1) # “不等于”  比较运算符  
# str1 = "apple"
# str2 = "banana"
# print (str1 < str2)

# 求圆的面积
# r = float(input('请输入 R：'))
# π = 3.14
# s = π * (r ** 2)
# print(f'面积等于：{s}')

# height = float(input('请输入身高（m）：'))
# weight = float(input('请输入体重（kg）：'))

# bmi = weight / height ** 2
# print(f'您的bmi值为：{int(bmi)}')

# 逻辑运算符 and（与）、or（或）、not（非/取反，表达式为真，则结果为假）
x = 2
y = 5
z = 4
if x > y or z > y:
    print('正确')
else :
    print('错误')

x1 = 2
y1 = 5
z1 = 6
if not x1 > y1:
    print('正确')
else :
    print('错误')

# 短路运算
a = 1
b = 2
c = 3
result = (a < b) and (b >= 0) or (c < 0)
print(result)

print(4 ** (2 ** 2) % 11)  # 百分号表示除法取余 





