'''
数据序列（Sequence）是指一种有序的数据集合，可以按照索引访问其中的元素。Python 提供了许多用于操作数据序列的内置方法和函数
'''


'''
序列: +拼接 与 重复(*复制)
'''

# # 字符串 str
# str1 = 'hello' 
# str2 = 'world'
# print(str1 + str2)  # 拼接
# print(str1 * 10)

# # 列表 list
# list1 = ['陈子枫',10]
# list2 = ['李知恩',11]
# print(list1 + list2)
# print(list2 * 4)

# # 元组 tuple
# tuple1 = ('aa','bb')
# tuple2 = ('cc',)
# print(tuple1 + tuple2)



# in 方法，检查元素是否在列表中存在
# result = int(input('请输入数字：'))
# list3 = [1,2,3,4,5]
# if result in list3:
#     print(f'{result}. 已存在')
# else:
#     print(f'{result}. 不存在')

# 通过索引返回元素或 切片返回子序列
# len() 获取序列索引长度
# str1 = '陈子枫 诸葛亮'
# print(f'字符串长度为：{len(str1)}')

# list1 = ['陈',8,'zifeng']	# 列表、元组等一个元素为一个索引下标，并非按字符数
# print(f'列表长度为：{len(list1)}')

# dict1 = {1:'chenzifeng',2:'安琪拉',3:'凯皇'}		# 一个键值对占一个下标索引
# print(f'字典长度为：{len(dict1)}')


# # del 根据索引删除序列元素
# list2 = ['陈',8,'zifeng',10] 
# del list2[0:2]
# print(list2)

# dict2 = {'貂蝉':'diaochan','吕布':'lvbu','小乔':'xiaoqiao','周瑜':'zhouyu',}
# del dict2['吕布'] # 只能通过key去删除
# print(dict2)


# max 与 min 方法：比较最大值与最小值
# try:
#     num1 = float(input('请输入第一个数：'))
#     num2 = float(input('请输入第二个数：'))
#     num3 = float(input('请输入第三个数：'))
#     num4 = float(input('请输入第四个数：'))
#     list6 = [num1,num2,num3,num4]
#     max_num = max(list6)
#     min_num = min(list6)
#     print('-' * 20)
#     print(f'最大值为：{max_num}')
#     print(f'最小值为：{min_num}')
# except ValueError:
#     print("输入格式不正确")

# enuneratr() 方法:枚举对象， 输出 列表中所有元素索引
# list7 = [10,20,30,40,50]
# for index,fruit in enumerate(list7):	#在这个示例中，fruits 是一个列表，我们使用 enumerate() 函数在 for 循环中迭代该列表。在每次迭代中，enumerate() 返回一个包含当前索引和对应元素的元组 (index, fruit)。我们将这两个值分别赋给变量 index 和 fruit，然后打印它们
# 	print(key,value)


'''
数据系列 容器转换
'''
# 把其它类型转换成列表list
# my_tuple1 = (1,2,3,4,5)
# my_set1 = {1,2,3,4,5}
# my_dict1 = {1:'梦奇', 2:'安琪拉', 3:'刘婵', 4:'诸葛亮', 5:'大乔'}
# print(list(my_tuple1))
# print(list(my_set1))
# print(list(my_dict1))	# 字典只能打印 key

# print('- ' * 10)

# # 其它类型转换为 元组 tuple
# my_list2 = [1,2,3,4,5]
# my_set2 = {1,2,3,4,5}
# my_dict2 = {1:'梦奇', 2:'安琪拉', 3:'刘婵', 4:'诸葛亮', 5:'大乔'}
# print(tuple(my_list2))
# print(tuple(my_set2))
# print(tuple(my_dict2))

# print('- ' * 10)

# # 其它类型转换为 集合 set ,转集合后可以去重，集合有去重的属性
# my_list3 = [1, 2, 3, 4, 5, 1, 2]
# my_tuple3 = (1, 1, 2, 3, 4, 5)
# my_dict3 = {1:'梦奇', 2:'安琪拉', 3:'刘婵', 4:'诸葛亮', 5:'大乔'}
# print(set(my_list3))
# print(set(my_tuple3))
# print(set(my_dict3))	# 字典只能打印 key


# import random
# # 定义一个字符串str1，它包含数字、小写字母和大写字母
# str1 = '123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

# # 初始化一个空字符串code，用于存放随机选择的字符
# code = ''

# # 循环4次，每次从str1中随机选择一个字符并添加到code中
# for i in range(4):
#     # 随机选择一个索引index，范围是0到str1的长度减1
#     index = random.randint(0,len(str1) - 1)
#     # 将str1中对应索引的字符添加到code中
#     code += str1[index]

# # 打印生成的随机字符串code
# print(code)
'''
random.randint(0, len(str1) - 1)：这行代码用于生成一个随机索引，范围是0到str1的长度减1。random.randint()是Python的random模块中的一个函数，用于生成一个指定范围内的随机整数。
code += str1[index]：这行代码将str1中随机选择的字符添加到code字符串中。+=是一个字符串拼接操作符，它将左侧的字符串与右侧的字符串拼接起来。在这里，它将code和str1中对应索引的字符拼接起来。
for i in range(4)：这行代码是一个for循环，循环4次。每次循环，它都会从str1中随机选择一个字符并添加到code中。因此，最后生成的code字符串将包含4个随机选择的字符。
'''


