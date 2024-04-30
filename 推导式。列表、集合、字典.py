'''
列表推导式，核心作用是创建有规律的序列

变量名 = [表达式 for 变量 in 序列操作方法]
'''


# list1 = [i for i in range(5,10) if i % 2 ==0]
# print(list1)


# for 循环嵌套列表推导式
# 基本语法：变量 = [表达式 for 临时变量 in 序列 for 临时变量 in 序列]
# 打印出 [(1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

# 使用常规 for 循环
# list1 = []
# for i in range(1,3):
# 	for j in range(0,3):
# 		tuple1 = (i,j)
# 		list1.append(tuple1)
# print(list1)

# # 使用列表推导式实现
# list2 =[(i,j) for i in range(1,3) for i in range(0,3)]
# print(list2)

'''
字典推导式
格式： 变量 = {key:value for key,value in 序列}
'''
# 案例1，创建一个字典，key是 1-5 ，value是这个key的2次方 
# dict1 = {i:i**2 for i in range(1,10)} 
# print(dict1)

# 案例2，两个列表合并成一个字典 
# list1 = ['name', 'age', 'gender']
# list2 = ['陈子枫', '22', '男']

# # 使用字典推导式创建一个名为person的字典，其键值对由list1和list2中对应的元素构成
# # 字典的键来自list1，值来自list2
# # 在此过程中，i是索引，范围是0到len(list1)-1（即列表的长度减一）
# #在字典推导式的表达式中，我们使用 for i in range(len(list1)) 来遍历这些索引值，然后根据索引值来同时访问 list1 和 list2 中的对应元素
# person = {list1[i]:list2[i] for i in range(len(list1))}
# print(person)

 # 案例3：提取字典中的目标数据
# counts = {'mbp':256, 'hp':158, 'dell':351, 'lend':81} 
# counts = {key:value for key,value in counts.items() if value >= 200} #首先创建了一个包含不同品牌计数的字典。然后，使用字典推导式遍历原始字典中的键-值对。只有当值大于等于 200 时，才会将该键-值对添加到新的字典中。最后，通过打印语句将筛选后的字典输出到控制台。输出结果将只包含计数大于等于 200 的品牌及其对应的计数
# print(counts)

# 集合推导式，最大功能是去重
# list1 = [1,1,2]
# set1 = {i**2 for i in list1}
# print(set1 )

