
# 创建一个 list 列表
# list1 = ['唐僧','孙悟空','猪八戒',666,'沙僧','孙悟空']

# 列表索引查询（list）
# print(list1[2])     # 从左开始索引是从 0 开始
# print(list1[-1])    # 反着从右索引是从 “-1” 开始
# # print(type(list1))  # 检测当前是否为 list 类型

# # 切片查询，注意切片顾头不顾尾
# print(list1[1:4])

# # index() 方法。如果你想找到元素在列表中的位置（索引），如果有说个则只返回第一个点索引。你可以使用 index() 方法。如果元素不在列表中，index() 方法会抛出一个异常
# print(list1.index('沙僧'))

# # in 操作符。你可以使用 in 操作符来检查元素是否存在于列表中，返回 true 或 false
# print('猪八戒' in list1)

# # count() 方法：你可以使用 count() 方法来获取列表中某个元素的数量
# print(list1.count('孙悟空'))		# 输出为 2次

# list1.append('关羽') # append() 方法是在后面增加一个元素
# print(list1)
# list1.extend(['宋江',520]) # extend([])方法是在后面增加多个元素
# print(list1)

# 删除：可以使用remove()方法删除列表中的一个指定元素，或者使用pop()方法删除列表中的一个指定位置的元素。
# list1.remove('孙悟空') # 列表中有多个相同元素时，只移除第一个匹配到的元素
# print(list1)
# list1.pop(0) # 通过指定索引去匹配移除,只能设置一个
# print(list1)
# list1.pop(1) 
# print(list1)

# 修改 方法,中括号内为索引位置，后面为 替换后的内容
# list1[2] = 18
# list1[5] = '齐天大圣'
# print(list1)

'''
排序
'''
# sort() 方法：这是 Python 中内置的排序方法。它会对列表进行就地排序，这意味着它不会创建新的列表，而是直接修改原来的列表。这是一个非常重要的区别，因为其他一些排序函数会返回一个新的列表，而不是修改原来的列表
# numbers = [1,6,2,4,5]
# numbers.sort()
# print(numbers)
# numbers.sort(reverse = True)  # sort() 的 reverse 参数：默认情况下，sort() 方法是升序排序。如果你想降序排序，可以设置 sort() 方法的 reverse 参数为 True。
# print(numbers)


# sorted() 函数：这个函数会返回一个新的排序列表，原列表不会被改变。这个函数对于需要排序但不希望改变原列表的情况非常有用。
# numbers_1 = sorted(numbers)
# print(numbers_1)

# key 参数：如果你想根据列表中的特定元素或者某种条件进行排序
# numbers.sort(key = abs)  # abs 根据绝对值大小进行排序
# print(numbers)


'''
循环遍历
'''
# myList = [1,2,3,4,5,6]
# for item in myList:
# 	print(item,end='')

'''
案例. 求（凡是 6 的倍数）幸运数字。输入任意数字，生成列表，如50，生成列表为1-50，
'''
# # 创建一个空列表，用于存储用户输入的数字
# nums = []

# # 创建一个空列表，用于存储可以被6整除的数字
# lucky = []

# # 请求用户输入一个数字，作为输入范围的界限
# num = int(input('请输入你要输入的数字：'))

# # 循环遍历从1到用户输入数字的范围，将每个数字添加到 nums 列表中
# for i in range(1,num+1):
#     nums.append(i)

# # 遍历 nums 列表中的每个数字
# for i in nums:
#     # 如果当前数字可以被6整除，则将其从 nums 列表中移除，并添加到 lucky 列表中
#     if i % 6 == 0:
#         nums.remove(i)
#         lucky.append(i)

# # 打印未经过过滤的数字列表
# print(nums)

# # 打印可以被6整除的数字列表
# print(lucky)


'''
将 8 名教师，随机分配到 3 个班级
'''
# import random  # 导入random模块，用于生成随机数

# rooms = [[], [], []]  # 创建一个空的列表，用于存储每个班级的教师
# teachers = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']  # 创建一个包含8个教师名字的列表
# for i in teachers:  # 遍历教师列表
#     index = random.randint(0, 2)  # 生成一个随机整数，范围是0到2（包括0和2）
#     rooms[index].append(i)  # 将当前教师添加到对应班级的列表中

# i = 1  # 初始化班级索引为1
# for room in rooms:  # 遍历班级列表
#     print(f'第{i}个班级中的讲师：{room}')  # 打印出当前班级的索引和该班级中的教师列表
#     i += 1  # 班级索引加1





