'''
捕获输入的异常
'''
# def validate_input(input_string):
#     try:
#         # 只允许输入英文和数字
#         if not input_string.isalnum():
#             raise ValueError("输入的字符串必须是英文和数字")
#     except ValueError as e:
#         print(e)

# # 测试函数
# text = input('请输入')
# validate_input("123abc")
# validate_input("abc123")
# validate_input("abc@123")
# validate_input("abc123@")
# validate_input("abc123abc")



# a = 10
# b = a
# # id()：打印变量a的内存地址，id(变量名称) 为查询变量内存地址方法
# print(id(a),id(b))

# a = [1, 2, 3]
# b = a
# a = [10,20,30]
# print(id(b),b,id(a),a)

# def func(names):
#     names.append('D')
#     print(list1)
# list1 = ['A','B','C']
# func(list1)

# print(list1)


# def func1(num1,num2):
#     name1 = 3
#     print(num1, num2)
# num1 = 1
# num2 = 2
# func1(num1, num2)

# print(num1, num2)



# def fibonacci(n):
#     fib_sequence = [0, 1]  # 初始化斐波那契数列，列表中包含前两个元素 0 和 1
#     while len(fib_sequence) < n:  # 当列表的长度小于 n 时，继续循环
#         fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])  # 计算下一个斐波那契数，并将其添加到列表的末尾
#     return fib_sequence  # 返回生成的斐波那契数列

# print(fibonacci(16))  # 调用函数并打印生成的斐波那契数列，长度为 10

# def f(n):
#     if n ==10:
#         return 1
#     return (f(n+1) + 1) *2
# print(f(5))


'''
lambda arguments: expression
lambda表达式是 Python 中一种匿名函数的简洁写法。它可以用来创建简单的函数，而不需要使用def关键字来定义.   
lambda函数的定义格式如下：
其中，arguments是一个或多个参数（可以包含可选参数和关键字参数），用逗号分隔；expression是一个表达式，该表达式的计算结果就是该匿名函数的返回值。
'''
# add = lambda x: x + 1
# print(add(5))

# add = lambda x, y: x + y
# print(add(5, 10))

# nums = [1, 8, 3, 6, 5]
# nums.sort() # 排序方法
# print(nums)



# 定义一个名为fn1的函数，它接受三个参数：num1，num2和f
# def fn1(num1, num2, f):

#     # 使用abs函数分别计算num1和num2的绝对值，然后返回这两个绝对值的和
#     return abs(num1) + abs(num2)

# # 调用fn1函数，传入-10和10作为num1和num2的值，abs函数作为f的值
# # 输出：由于abs函数被应用到num1和num2上，结果为它们绝对值的和，所以输出为20
# print(fn1(-10, 10, abs))

# # 调用fn1函数，传入-10.4和10.8作为num1和num2的值，round函数作为f的值
# # 输出：由于fn1函数内部并未使用到f参数，所以round函数并未生效，结果仍为num1和num2绝对值的和，输出为20.4
# print(fn1(-10.4, 10.8, round))

# 定义一个函数，参数为n
# def function(n):
#     # 返回n的平方
#     return n ** 2
# # 定义一个列表list1
# list1 = [1, 2, 3, 4, 5, 9]
# # 使用map函数，将list1中的每个元素传入function函数，并将结果存入list2
# list2= list(map(function, list1))
# # 打印list2
# print(list2)


# 定义一个函数，参数为n
def function(n):
    # 返回n除以2的余数是否为0 的数字
    return n % 2 == 0
# 定义一个列表
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# 使用filter函数，将list1中的元素满足function函数的条件的过滤出来，并返回
result = list(filter(function, list1))
# 打印结果
print(result)