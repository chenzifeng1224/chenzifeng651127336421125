# class MyClass():
#     # 定义hbs函数
#     def hbs(selt):
#         # 打印湖北省
#         print('湖北省')

#     # 定义gds函数
#     def gds(selt):
#         # 打印广东省
#         print('广东省')

# # 实例化MyClass类
# sf = MyClass()
# # 调用hbs函数
# sf.hbs()
# # 调用gds函数
# sf.gds()


'''
 class 外部添加属性
'''
# class MyClass():
#     pass
# obj1 = MyClass()

# obj1.name = '周杰伦'
# obj1.age = 30
# obj1.sex = '男'

# print(obj1.name)
# print(obj1.age)
# print(obj1.sex)

# class MyClass():
#     def info(self):
#         """
#         让实例对象打印出自己的名字、年龄和性别。

#         参数：
#         self -- 实例对象

#         返回值：
#         无
#         """
#         print(f'我的名字：{self.name}，我的年龄：{self.age}，我的性别：{self.sex}')

# # 实例化两个对象
# p1 = MyClass()
# p1.name = '张三'
# p1.age = 20
# p1.sex = '女'
# p1.info()   # 通过p1这个类的实例调用了info()方法

# p2 = MyClass()
# p2.name = '李四'
# p2.age = 25
# p2.sex = '男'
# p2.info()   


# 定义 一个 “人” 的类
# class Person:
#     def __init__ (self, name, sex, age):
#         """
#         构造函数，用于初始化对象的属性值

#         参数：
#         name -- 对象的名称
#         sex -- 对象的性别
#         age -- 对象的年龄
#         """
#         self.name = name
#         self.sex = sex
#         self.age = age

# # 实例化对象
# p1 = Person('安琪拉', '女', 30)
# p2 = Person('诸葛亮', '男', 35)
# # 实例化两个对象
# car1 = Person('安琪拉', '女', 30)
# car2 = Person('诸葛亮', '男', 35)

# # 调用对象的属性
# print(f'安琪拉个人资料：{p1.name}, {p1.sex}, {p1.age}')
# print(f'诸葛亮个人资料：{p2.name}, {p2.sex}, {p2.age}')
# print(f'诸葛亮资料：{p2.name}, {p2.sex}, {p2.age}')


# 定义一个Car类，用于创建汽车对象
# class Car:
#     # 初始化方法，用于传入汽车品牌、颜色和价格
#     def __init__ (self, brand, color, price):
#         self.brand = brand
#         self.color = color
#         self.price = price

#     # 重写__str__方法，用于返回汽车信息
#     def __str__(self):
#         return f'品牌：{self.brand}，颜色：{self.color}，价格：{self.price}'
#         pass
# # 创建两个汽车对象
# car1 = Car('奔驰','黑色',120000)
# car2 = Car('宝马','白色',150000)
# # 打印两个汽车对象
# print(car1, car2, sep='\n')     # sep 参数表示在输出多个值时，各个值之间的分隔符，这里设置为'\n',即换行符


# 定义一个MyClass类，用于创建一个类对象
# class MyClass:
#     def __init__(self, name, age):
#     # 初始化方法，用于传入类名和描述
#     def __init__(self, name, description):
#         self.name = name
#         self.age = age
#         self.description = description

#     def __del__(self):
#         print(f'{self.name}与{self.age}被删除了')
# # 创建两个对象
# obj1 = MyClass('张三', 25)
# del obj1  # 删除对象
# print(obj1) # 打印对象的内存地址，看对象是否被删除1
#     # 重写__str__方法，用于返回类信息
#     def __str__(self):
#         return f'类名：{self.name}，描述：{self.description}'
#         pass
# # 创建一个类对象
# obj1 = MyClass('汽车', '汽车类')
# # 打印出类对象的信息
# print(obj1)


# 定义一个MyClass类，用于创建一个类对象
# class MyClass:
#     # 初始化方法，用于传入类名和描述
#     def __init__(self, name, description):
#         self.name = name
#         self.description = description

#     # 重写__str__方法，用于返回类信息
#     def __str__(self):
#         return f'类名：{self.name}，描述：{self.description}'
#         pass
# # 创建一个类对象
# obj1 = MyClass('汽车', '汽车类')
# # 打印出类对象的信息
# print(obj1)


'''
学员成绩案例
'''
# class Student:    
#     def __init__(self, name, score):
#         """
#         构造函数，用于初始化对象的属性name和score

#         参数:
#         name (str): 对象的名称
#         score (int): 对象的分数
#         """
#         self.name = name
#         self.score = score
    
#     def print_score(self):
#         # 判断分数是否大于等于90
#         if self.score >=90:
#             # 返回优秀评级
#             return f'学员姓名：{self.name}，成绩：{self.score}，评级：优秀'
#         # 判断分数是否大于等于80
#         elif self.score >=80:
#             # 返回良好评级
#             return f'学员姓名：{self.name}，成绩：{self.score}，评级：良好'
#         # 判断分数是否大于等于60
#         elif self.score >=60:
#             # 返回中等评级
#             return f'学员姓名：{self.name}，成绩：{self.score}，评级：中等'
#         # 否则返回不及格评级
#         else:
#             return f'学员姓名：{self.name}，成绩：{self.score}，评级：不及格'
        

# # 创建一个学生实例，姓名和分数
# zhoujielung = Student('周杰伦', 50)
# # 打印出学生的成绩评级
# print(zhoujielung.print_score())

# # 创建另一个学生实例，姓名和分数
# zhangliangying = Student('张靓颖', 99)
# # 打印出学生的成绩评级
# print(zhangliangying.print_score())



# 定义一个名为 Person 的类
# class Person:
#     # 构造函数，用于初始化 Person 对象的属性
#     def __init__(self, name, weight):
#         # 实例变量 self.name 存储姓名
#         self.name = name  
#         # 实例变量 self.weight 存储体重
#         self.weight = weight

#     # 定义一个字符串表示方法，用于返回 Person 对象的信息
#     def __str__(self):
#         return f'姓名：{self.name}，体重：{self.weight} kg'

#     # 定义一个方法，用于模拟跑步
#     def run(self):
#         # 每次跑步后，体重减少 1.5 公斤
#         self.weight -= 1.5

#     # 定义一个方法，用于模拟吃饭
#     def eat(self):
#         # 每次吃饭后，体重增加 2.5 公斤
#         self.weight += 2.5
#         # 返回一个字符串，指示吃完饭后的体重
#         return f'吃饭一次后，体重为：{self.weight} kg'

# xiaoming = Person('小明', 70)
# print(xiaoming)

# xiaoming.run()
# print(xiaoming)

# xiaoming.eat()
# print(xiaoming.eat())


# class Game(object):
#     # 定义类属性
#     top_score = 0

#     #初始化方法
#     def __init__(self,player_name):
#         self.player_name = player_name

#     # 定义静态方法，输出游戏说明
#     @staticmethod
#     def game_description():
#         print('这里是游戏说明信息')

#     # 定义类方法
#     @classmethod
#     def show_top_score(cls):
#         print(f'当前游戏最高分是{cls.top_score}')
    
#     # 定义实例方法，start_game
#     def start_game(self):
#         print(f'{self.player_name} 开始游戏')

# # 创建游戏实例
# tangmumao = Game('汤姆猫')
# tangmumao.start_game() 

# # 显示历史最高分
# Game.show_top_score()

# Game.game_description()



'''
银行账户系统
'''
# 定义一个银行账户基类
class BankAccount:
    def __init__(self, account_number, owner_name, initial_balance=0.0):
        self.__account_number = account_number  # 私有属性，使用 __ 开头，表示属性为私有属性
        self.owner_name = owner_name
        self.__initial_balance = initial_balance    # 私有化余额

    




        