# def greet(name):
# 	return name + ',你好'
# print(greet('刘备'))

# 下面这种方式更简洁，推荐
# def greet(name):
# 	return f'{name},你好'
# print(greet('刘备'))

# 定义一个函数名为 add_numbers，它接受三个参数 x, y, z
# def add_numbers(x,y,z):
 
 # 定义一个变量用于计算 x + y + z 的和
 # result = x + y + z
 
 # 返回计算的结果
 # return result

# 调用上面定义的函数，传入参数 10, 45, 5，返回的结果赋值给变量 result
# result = add_numbers(10,45,5)

# 使用 print 函数输出变量 result 的值
# print(result)

# def return_unm():

# 	return 1, 2, 3, 4
# result = return_unm() 
# print(result)
# print(result[0], result[1], result[2], result[3],)

# def return_unm(a,b,c,d):
# 	result = a * b * c *d
# 	return result
# result = return_unm(1,2,3,4) 
# print(result)

# def calculate_operations(num1, num2):
#     """
#     计算两个数字的加、减、乘、除的结果。
    
#     参数：
#     num1 (float): 第一个数字。
#     num2 (float): 第二个数字。
    
#     返回值：
#     tuple: 包含加、减、乘、除的结果。
#     """
#     result_add = num1 + num2
#     result_sub = num1 - num2
#     result_mul = num1 * num2
#     result_div = num1 / num2
#     return result_add, result_sub, result_mul, result_div

# # 调用函数并打印结果
# s1 = calculate_operations(20, 5)
# print(s1)  # 输出：(25.0, 15.0, 100.0, 4.0)


'''
定义 函数说明文档 示例 ,先在函数体内部定义函数说明文档，然后使用 “help(被调用的函数名称) 打印”
'''
# def add_numbers(num1, num2):

#     """
#     这个函数接受两个数字作为输入，然后返回它们的和。

#     参数:
#     num1: 一个整数类型的数字。
#     num2: 另一个整数类型的数字。

#     返回:
#     返回两个输入数字的和。

#     异常:
#     如果输入的数字不是整数，将抛出类型错误异常。
#     """
#     # return num1 + num2

# help(add_numbers) 	# 查询函数注释，打印


'''
验证码函数示例
'''
# def generate_code(num):
#     """
#     生成一个由随机字符组成的验证码。
    
#     参数：
#     num：要生成的验证码长度,传入int型数值。
    
#     返回值：
#     生成的随机验证码。
#     """
#     import random  # 导入random模块，用于生成随机数。
    
#     str1 = '123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'  # 定义包含所有可能字符的字符串。
#     code = ''  # 初始化验证码变量为空字符串。
    
#     for i in range(num):  # 循环num次，每次生成一个随机字符。
#         index = random.randint(0, len(str1) - 1)  # 生成一个0到len(str1)-1之间的随机整数，作为字符在str1中的索引。
#         code += str1[index]  # 从str1中获取对应索引的字符，并添加到验证码变量code中。
    
#     return code  # 返回生成的验证码。

# # 调用函数生成长度为8的验证码，并将其赋值给变量verification_code。
# verification_code = generate_code(8)
# print(verification_code)  # 打印生成的验证码。



'''
嵌套函数
'''

# def funcB():
#     print('这是B函数的部分')
#     print('')

# def funcA():
#     print('这是A函数的1部分')
#     funcB() # 嵌套这个函数（引用）
#     print('这是A函数的2部分')

# funcA()   # 调用上方函数


# def print_lines(num,length):
#     """
#     作用：输出分割线
    
#     输入参数
#     num：分割线行数，int
#     length：单行下划线数量，int

#     返回：返回字符串
#     """
#     for i in range(num):
#         print('_ ' * length)
# # help(print_lines)

# print_lines(4,20)

# def pingjunshu(num1, num2, num3):
#     """
#     计算三个数的平均值。

#     参数:
#     num1 (int): 第一个数字。
#     num2 (int): 第二个数字。
#     num3 (int): 第三个数字。

#     返回:
#     float: 三个数字的平均值。
#     """
#     sum = num1 + num2 + num3    # 函数逻辑
#     # 返回结果
#     return sum / 3
# # 调用函数
# print(int(pingjunshu(15, 20, 5)))


# 案例：将 字符串 “1.2.3.4.5” 通过函数处理输出为 5-4-3-2-1
# def func(str1):
#     str1 = str1[::-1] # 反转字符串顺序
#     return str1.replace('.','-') # 替换

# str2 = '1.2.3.4.5'
# print(func(str2))


'''
通过 global 关键字声明局部变量为全局变量，使用函数体内部的局部变量修改全局变量
'''
# num = 10
# def func():
#     global num
#     num = 20
# func()
# print(num)

# 定义一个名为test1的函数，该函数不接受任何参数，并返回整数50
# def test1():
#     return 50

# # 定义一个名为test2的函数，接受一个参数num，并打印这个数字
# def test2(num):
#     print(num)

# # 调用test1函数，并将其返回值（50）赋值给变量r
# r = test1()
# # 调用test2函数，并将变量r作为参数传递给该函数（因此，会打印数字50）
# test2(r)

# def function1(name,age,address):
#     return print(f'我的名字叫：{name}，今年：{age}岁了，我的地址是：{address}')  
    
# function1("陈子枫","25","shenzehnshi")

# def function1(name,age,address):
#     return print(f'我的名字叫：{name}，今年：{age}岁了，我的地址是：{address}')  
    
# function1(age = 25 ,name = "chenzifeng", address = "shenzehnshi")


# 函数默认值,缺省参数只能放右侧，传递了参数，以传递的为主，没有传递则按默认的
# def user_info(name, age, gender = '男'):
#     print(f'我的名字叫：{name}，今年： {age} 岁，我是： {gender} 性')
# user_info('陈子枫', '25', '男')
# user_info('诸葛亮', '88')
# user_info('诸葛亮', '88', '女')



'''不定长参数，不用提前定义函数传参数量'''

# 位置参数（*args），最后返回的是一个元组
# def user_info(*args):
#     print(f'我叫{args[0]}，性别{args[1]}，今年{args[2]}岁了')

# user_info('安琪拉', '女', 20)

# #关键字参数 （**kwargs），返回字典类型
# def user_info1(**kwargs):
#     print(f'我叫{kwargs["name"]}, 我是{kwargs["gender"]}, 今年{kwargs["age"]}岁')

# user_info1(name='安琪拉', age=22, gender='女')



''' 元组与字典拆包'''

# def func():
#     return 100,200

# num1,num2 = func()
# print(num1)
# print(num2)
# print(num1,num2)


# dict1 = {'name':'小明', 'age':18}

# a,b = dict1
# print(a)
# print(b)
# print(dict1[a])
# print(dict1[b])



''' 数据交换 '''

# c1 = 10
# c2 = 20

# tem = c1 # 增加临时变量
# c1 = c2
# c2=tem
# print(c1,c2)


# c1 = 10
# c2 = 20
# c1 = c2 + c1
# c2 = c1 - c2
# c1 = c1 - c2 
# print(c1,c2)

# # 这种方式更长用
# c1 = 10
# c2 = 20
# c1, c2 = c2, c1
# print(c1,c2)


# c1 = 10
# c2 = 20
# c3 = 30
# c1, c2, c3 = c2, c1, c3
# print(c1, c2, c3)


''' 案例 通讯录增删改查 '''

def menu():
    """
    打印菜单，包含以下选项：
    1. 添加学员信息
    2. 删除学员信息
    3. 修改学员信息
    4. 查询学员信息
    5. 遍历所有学员信息
    6. 退出系统
    """
    print('-' * 40)
    print('1,添加学员信息')
    print('2,删除学员信息')
    print('3,修改学员信息')
    print('4,查询学员信息')
    print('5,遍历所有学员信息')
    print('6,退出系统')
    print('-' * 40)



# 创建一个空列表，用于存储信息
info = []

try:
    # 添加学生
    def add_student():
        # 定义一个字典来存储学生信息
        info_aict = {}
        # 通过input函数获取用户输入的学生姓名，并将其赋值给字典的'name'键
        info_aict['name'] = input('请输入学员姓名：')
        info_aict['age'] = int(input('请输入学员年龄：'))
        info_aict['mobile'] = int(input('请输入学员手机号：'))
        # 声明全局变量'info'
        global info
        # 将字典'info_aict'添加到全局变量'info'中
        info.append(info_aict)
        print('学员信息添加成功')
        # 打印全局变量'info'的内容
        print(info)

    # 删除学生
    def del_student():
        # 通过输入获取要删除的学员姓名
        name = input('请输入您要删除学员的姓名：')
        
        # 遍历学员信息列表
        for i in info:
            # 如果找到了要删除的学员
            if i['name'] == name:
                # 从列表中移除该学员信息
                info.remove(i)
                print('学员信息删除成功')
                print(info)
                # 结束循环
                break
        
        else:
            print('没有找到该学员信息')

    # 修改学生
    def modify_student():
        name = input('请输入您要修改的学员姓名：')
        global info
        for i in info:
            if i['name'] == name:
                i['name'] = input('请输入修改后的学员姓名：')
                i['age'] = input('请输入修改后的学员年龄：')
                i['mobile'] = input('请输入修改后的学员手机号：')
                print('学员信息修改成功')
                print(info)
                break
        else:
            print('没有找到该学员信息')
            
    # 查询某个学员信息
    def inquire_stident():
        name = input('请输入您要修改查询的学员姓名：')         
        for i in info:
            if i['name'] == name:
                # i index =  info.index(i)
                print(f'学员的姓名：{i["name"]}，学员的年龄：{i["age"]}，学员的手机号：{i["mobile"]}')
                break
        else:
            print('没有找到该学员信息')

    # 遍历所有学员信息
    def show_all_student(): 
        for i in info:
            print(f'学员的姓名：{i["name"]}，学员的年龄：{i["age"]}，学员的手机号：{i["mobile"]}')  


except ValueError:
     print("您输入的不合法，请重新输入！")

while True:
    try:
        # 调用学员系统菜单函数
        menu()
        user_num = int(input('请输入您要操作的功能序号：'))
        print(user_num)
        if user_num == 1:
            # 添加
            add_student()

        elif user_num == 2:
            # 删除
            del_student()
        elif user_num == 3:
            # 修改
            modify_student()
        elif user_num == 4:
            # 查询
            inquire_stident()
        elif user_num == 5:
            # 遍历
            show_all_student()
        elif user_num == 6:
            # 退出系统
            print('感谢您使用，再见')
            break
        else:
            print('输入有误，请重新输入')
    except ValueError:
        print("输入不合法，请输入数字序号")

# add_student()
# del_student()
# modify_student() 
# inquire_stident()
# show_all_student()




