'''
元组（tuple）是Python中的一种数据类型，它是一个有序的，不可更改的集合，其中包含了多个元素，每个元素都可以是不同的类型。元组的格式如下：
mixed_tuple = ("apple", 4.5, True)    只有一个元素时，必须逗号结尾

'''
# tuple1 = ('橙子','apple',16)
# print(tuple1[1],tuple1[0])    # 根据下标打印元素



'''
连接多个元组，使用 + 
'''
# tuple3 = (1,22.3,'a')
# tuple4 = ('北京市','武汉市','上海市')
# print(tuple3 + tuple4)



'''
in/not in ,来判断元素是否存在元组中
'''
# tuple10 = (10,24,8)
# print(8 in tuple10)
# print(8 not in tuple10)  # 检查 8 不存在元组中，打印为 false


'''
字典 ，{"name":"tom"} ，冒号前面表示 键key，后面为值value   ，格式为{ 键 : 值}
'''
# dict1 = {'name': 'Tom', 'age': 20, 'gender': 'male'}
# print(dict1['name'])

'''
字典 增删操作
'''
# person = {}
# person['name'] = '陈子枫'  # 增加
# person['age'] = 22
# person['address'] = '湖北人在深圳'
# print(person)
# # del person['age']  # 删除
# # print(person)

# print(person.items())
# person['name'] = '张三丰'  # 变更键对应的值
# print(person)


# 创建一个用id表







# user1 = {} # 创建一个空字典，方便后续添加和删除
# user = {
#     '刘备':100,
#     '关羽':101,
#     '张飞':102,
#     '赵云':103,
#     '马超':104,
#     '黄忠':105,
#     '曹操':106    
# }

# 打印原始字典
# for user_name, i in user.items():
#     print(f'用户:{user_name}     编号:{i}')

# user1['吕布'] = 107     # 新增键值对到新字典中

# del user['张飞']    # 删除字典中的 键值对
# user['赵云'] = 2000     # 更新字典值
# value1 = user.pop('刘备')   

# # 打印修改后的user1字典
# for user_name,user_code in user.items():    # user_name表示键 与 user_code表示值，均为临时变量，表示键值对
#     print(f'用户:{user_name}     编号:{user_code}')


# mySet = set()
# mySet.add('汤姆')
# mySet.add(1)
# mySet.add(2)
# print(mySet)
# myList = list(mySet)
# print(myList[0])

# mySet = {
#     '中文': ['Chinese','中国語','중국어','Chino','لغة الصينية']
# }
# print(mySet)


'''
查询学生成绩
'''
# # 创建一个字典，存放成绩表
# student_score = {
#     '刘备': 85,
#     '关羽': 80,
#     '张飞': 41,
# }
# # 定义一个查询变量
# student_name = '马超'
# if student_name in  student_score:
#     score = student_score[student_name]
#     print(f'学生的成绩是：{score}') 
# else:
#     print(f'叫 “{student_name}” 的学生不存在')

'''
通讯录案例  ，增加、删除
'''
# 创建一个空列表，用于存储新增的用户信息
# address_list = []
# print('-' * 30)
# print('欢迎使用通讯录系统')
# print('【1】增加人员')
# print('【2】删除人员')
# print('【3】退出')
# print('-' * 30)
# 0

# while True:     # while True为死循环，当需要重复操作时就需要定义一个死循环，将循环内容放在 while True 缩进内
#     try:    # 输入字符类型不对等异常代码块，抛出错误提示,与 except ValueError 配合使用形成代码块
#     #  提示用户进行相关操作
#         user_num = int(input('请输入你要进行操作的编号：'))
#         if user_num == 1:
#             # 提示用户输入人员信息
#             personnel = {}
#             personnel['name'] = input('请输入人员姓名：')
#             personnel['age'] = int(input('请输入人员年龄：'))
#             personnel['mobile'] = int(input('请输入人员手机号：'))

#             # 把新增的人员信息添加到列表中
#             address_list.append(personnel)
#             print(address_list)    # 打印已添加后的列表

#         elif user_num == 2:
#             name = input('请输入要删除的人员名称：')
#             # 遍历列表中所有人员名称
#             for i in address_list:
#                 if i['name'] == name:
#                     address_list.remove(i)
#                     print('删除成功') 
#                     print(address_list)       
#                     break   # 终止循环  
#             else:
#                     print('没有找到该人员信息')
#         elif user_num == 3:
#             print('已退出，欢迎下次使用')
#             break   # 终止循环
#         else:
#             print('请按上述指定的编号输入，仅输入数字')
#     except ValueError:      # 输入字符类型不对等异常代码块，抛出错误提示，与 try: 配合使用形成代码块
#         print("无效的输入，请输入一个有效的整数")       
        

'''
集合可以使用 {}  或 set() 方法 创建集合，如果需要创建新的集合只能使用 set()
'''
# s1 = {10,20,10,30,40,50}
# print(s1)        # Python 3.7 版本以上使用{}创建的集合是有序的

# s2 = set(['刘备',20,'刘备',30,40,50])   # set（）方法，当需要创建一组数据时只能套用列表
# print(s2)       # 使用 set() 创建的集合是无序的

# s3 = set()      # 创建空集合只能使用 set()方法

'''
集合-添加元素
'''
# add() 方法：向集合里添加一个元素
# set4 = {1, 2, 3}
# set4.add(4)
# print(set4)

# # update() 方法：向集合里添加多个元素
# set5 = {1,2,3}
# set5.update([10, 20])
# set5.update(('孙悟空', '猪八戒')) # type: ignore
# print(set5)

'''
集合-删除元素
'''
# remove() 方法：从集合中删除指定元素。如果元素不存在，会引发 KeyError 异常。
# set6 = {1,2,3,4,5,6,7,8,9}
# set6.remove(1)

# # discard() 方法：从集合中删除指定元素。如果元素不存在，不会引发异常。
# set6.discard(3)
# print(set6)

# pop() 方法：随机删除并返回集合中的一个元素
# set6 = {1,2,3,4,4}
# my_set1 = set6.pop()
# print(my_set1)  # 输出：随机返回集合中的 1个元素
# print(set6)     # 输出：随机移除了1个元素 后的集合

'''
集合-修改元素，由于集合是不可变的，只能先删除后增加
'''
# set7 = {1,2,3,4,5,6,7}
# set7.remove(5)
# set7.add(50)
# set7.update([60,70,80])
# print(set7)

# 集合-查找元素：集合是无序的，因此不能通过索引来查找元素。但是可以使用 in 运算符来检查元素是否存在于集合中
# set8 = {1,2,10,4,5,6,7}
# print(10 in set8)


'''
集合-交集（Intersection）：返回两个集合中共同存在的元素。
'''
# set9 = {10,20,30,'b',50,60}
# set10 = {'a','b','c','d','e',20}
# my_set2 = set9.intersection(set10)  # 与集合的顺序无关，只输出交集结果
# print(my_set2)
# # 使用 & 进行交集
# my_set3 = set10 & set9
# print(my_set3)


'''
集合-并集（Union）:是将两个集合中的所有元素合并到一个新的集合中。在并集中，相同的元素只保留1个，不会重复出现。或使用  |  符号
'''
# set11 = {1,2,3,4,5}
# set12 = {4,5,6,7,8}
# my_set3 = set11.union(set12)
# print(my_set3)
# # 使用 | 进行并集
# my_set4 = set11 | set12
# print(my_set4)


'''
集合-差集(difference)返回第一个集合中存在而第二个集合中不存在的元素。（只会输出 第一个集合的不重合元素）
'''
set13 = {1,2,3,4,5}
set14 = {4,5,6,7,8}
my_set5 = set13.difference(set14)
print(my_set5)

my_set6 = set13 - set14  
print(my_set6)

# 对称差集—— 输出 两个集合不重叠部分的元素
my_set7 = set14.symmetric_difference(set13)
print(my_set7)


