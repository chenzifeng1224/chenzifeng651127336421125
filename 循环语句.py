
# for i in range(10,16): # 打印10-15
#     print(i)

# 求三角形是否成立，条件为其中两条边想加大于第三条边
# a = int(input('请输入第一条边长：'))
# b = int(input('请输入第二条边长：'))
# c = int(input('请输入第三条边长：'))
# if (a+b>c) and (a+c>b) and (b+c>a) and c>0 and a >0 and b >0 :  # 需要同时满足这些条件
#     print('这是一个合法的三角形')
# else:
#     print('这不是一个合法的三角形')
 
# 世界杯小组比赛得分（规则 实力值大则表示赢，赢+3，平局+1，输+0）
# a = int(input('请输入我们球队实力值：'))  # 提示用户输入我球队与其它球队实力
# b = int(input('请输入b球队实力值：'))
# c = int(input('请输入c球队实力值：'))

# avsb = (a>b)*3 + (a==b)*1  # 求每次比赛成绩，当布尔类型参与运算时为true时则按1计算，false时则按0计算
# avsc = (a>c)*3 + (a==c)*1

# zongchengji = avsb + avsc
# print(f'咱们队的成绩是：{zongchengji}')

# for i in range(10,16): # 打印10-15
#     print(i)

# for i in range(0,5): # 打印“好的” 打印5次
#     print('好的')
'''
while 循环，打印 1-10
i = 0  # 初始化计数器
while i <= 10:  # 编写循环条件（判断计数器是否达到了目标位置）
    print(f'{i+1}. ok')
    i += 1 # 在循环体内部 更新计数器
'''


# while 循环求和 1+...+100
# i = 98
# result = 0
# while i <= 100:
#     reselt = result + i   # 简写 reselt += i  ，代码解析 定义一个新变量为0，每执行一次循环，新变量加+初始变量在将结果赋值到新变量
#     i += 1  
# print(f'1+1+2+...+100={result}')


# 求 1-100 的偶数之和
# i = 1
# result = 0  #result表示每一次循环后的结果
# while i <= 100:
#     if i %2 == 0: # 判断是否为偶数，能整除的表示为偶数
#         result += i # 偶数求和
#     i += 1 # 累加
# print(f'1~100中偶数累加={result}')

# 求 1-100 的偶数奇数之和
# i = 1
# jieguo = 0
# while i <= 100:  
#     if i %2 != 0: 
#         jieguo += i  
#     i += 1
# print(f'1-100奇数之和={jieguo}')

# 输出1-10之间的奇数
# i = 1
# while i <= 10:
#     if i %2 != 0: # 根据除以2不为0，定义为基数  
#         print(i) #输出一个值
#     i += 1  #在输出的这个值上 +1

# 循环两大关键字 break(终止整个循环) continue （终止单次循环）
# i = 1
# while i <= 10:
#     if i %2 != 0: 
#         print(i) 
#     elif i >= 5: # 循环一旦满足此条件时，则终止执行
#         break  
#     i += 1 

# i = 1
# while i <= 10:
#     if i %2 != 0: 
#         print(i) 
#     elif i >= 5: # 循环一旦满足此条件时，则终止执行
#         break  
#     i += 1 
     
# i = 1
# while i <= 10:
#     if i %2 != 0: 
#         print(i) 
#     elif i >= 5: # 循环一旦满足此条件时，则终止执行
#         break
#     i += 1 
     

# i = 1
# while i <= 10:
#     if i == 6:
#         print(i) 
#         break #终止循环
#     i += 1  # 更新计数器
    
# i = 1
# while i <= 10:
#     if i == 5:
#         i += 1 # 使用 continue终止当前循环，必须手动 +1，否则会陷入死循环
#         print('5 跳过')
#         continue
#     print(i)
#     i += 1 

# 猜数字，猜对过关，三次机会
# import random   # 引用随机数函数
# i = 1   # 计数器
# banker = random.randint(1,10)   # 使用随机数函数给庄家这个变量赋值
# while i < 4:
#     user = int(input('请输入你猜的数字（1-10范围内）：'))
#     if user == banker:
#         print('您猜对了，过关')
#         break
#     elif user > banker:
#         print('您猜错了，您猜的大了')
#     elif user < banker:
#         print('您猜错了，您猜的小了')
#     i += 1  # 更新计数器

# 多层嵌套 while循环
# s = 1    # 初始化外层计数器
# while s < 4:
#     i = 1   # 初始化内层计数器
#     while i <= 3:
#         print('我想重复 3 句')
#         i += 1  # 内层计数器更新
#     print('不重复了，继续')
#     s += 1  # 外层计数器更新

# 打印 5*5的正方形矩阵，小格子使用*表示
# i = 1
# while i <= 5:   # 外层循环控制列
#     s = 1
#     while s <= 5:   # 内层循环控制行
#         print( '*  ',end='')    # 使用“ end=‘’ ”去掉自动默认自动换行属性
#         s += 1
#     print('')   # 添加一个换行符
#     i += 1

'''
while循环 
外层循环控制 "行"
内层循环控制 "行"
'''

# i = 1
# while i <= 5:
#     s = 1
#     while s <= i: # 将内层循环的 判断条件改为变量，此代码中则是 每执行一次内层循环 i则+1
#         print('*  ',end='') 
#         s += 1
#     print('')
#     i += 1


# 打印 99 乘法表
# i = 1
# while i<=9:
#     s = 1
#     while s <= i:
#         print(f'{s}x{i} = {i*s}',end='  ')
#         s += 1
#     print('')
#     i +=1

# for 循环 
# for i in range(0,11,2):  # 括号内的第一个数表示开始值，第二个数表示终止值（不含本身），第三个值表示步长
#     print(i)

# result = 0
# for i in range(0,101):
#     result += i
# print(result)

# result = 0
# for i in range(0,101):
#     if i %2 == 0:
#         result += i
# print(result)

# str1 = 'chenzifeng'
# for i in str1:
#     if i == 'f':
#         break
#     print(i,end='')

# print("\t")

# str1 = 'chenzifeng'
# for i in str1:
#     if i == 'f':
#         continue
#     print(i,end='')

# 登录校验 for循环案例
# 定义变量，记录登录次数
# trycount = 0 
# 定义循环条件，3次则判断错误
# for i in range(3):
#     #更新登录次数
#     trycount += 1
#     username = input('请输入你的账号：')
#     password = input('请输入你的密码：')
#     if username == "admin":
#         if password == 'admin888':
#             print('登录成功')
#             break
#         else:
#             print(f'密码输入错误，你还有{3-trycount}次机会')
#     else:
#         print(f'用户名错误，你还有{3 - trycount}次机会')

# for 打印99乘法表
# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f'{j}x{i}={i*j}',end='    ')
#     print('')

# i = 0
# while i<5:
#     if i == 2:
#         print('gun dan')
#         break 
#     print('laopodarenwpcuole')
#     i += 1
#当 while 循环正常结束后执行 else代码，否则不执行
# else:
#     print('haha,bucuoo')


# str1 = 'chenzifeng'
# for i in str1:
#     if i == 'f':
#         print('  遇f不打印')
#         break
#     print(i,end='')
# else:
#     print('正常执行完毕')

# str1 = 'chenzifeng'
# for i in str1:
#     if i == 'f':
#         print('  遇f不打印')
#         continue
#     print(i,end='')
# else:
#     print('正常执行完毕')

#绘画五角星
# import turtle
# #调用时间延迟
# import time
# for i in range(5):
#     turtle.forward(100) 
#     #线条旋转144度
#     turtle.right(144) 
# time.sleep(5)

# 题目 有一个数字，不知道具体是多少，用3除剩余2 
# 初始化计数器
i = 1
# 编写循环条件
# while i <= 100:
#     # 判断
#     if i % 3 == 2 and i % 5 == 3 and i % 7 == 2:
#         print(i)
#     # 更新计数器
#     i += 1

# for i in range(1, 101):
#     if i % 3 == 2 and i % 5 == 3 and i % 7 == 2:
#         print(i)

# 报数游戏，例如一共50个学生参与游戏，游戏规则是从1开始报数，一人顺序报一个数，遇到尾数为5或5的倍数的人跳过，请问一共有多少个人参与报数
# 定义一个变量，用于获取学生数量
# n = int(input('请输入学生数量：'))
# # 定义一个变量，用于统计多少人报数了
# count = 0
# for i in range(1,n+1):
#     # 判断数字尾数为 5
#     if i % 10 == 5:
#         # 在这个 if 条件下跳过
#         continue
#     # 判断数字是 5的倍数
#     if i % 5 == 0:
#         continue
#     # 如不满足以上 if 条件，则对 count 进行 +1 操作
#     count += 1
# print(f'{n}个同学，共报数{count}人')






  







