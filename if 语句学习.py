# age = int (input('请输入年龄：'))
# if age >= 18:
#     print('已成年')
#     print('可以继续')
# elif age <= 0:
#     print('年龄非法')

# else:
#     print('未成年')

# grade = float(input('请输入分数：'))

# if grade >= 80:    
#     if grade >120:
#         print('优秀') 
#         print('获得一等奖') 
#     else:
#         print('良好')

# elif grade >=60: 
#     print('及格') 
# elif grade >= 0 and gr < 50:
#     print('不及格')

# else:
#     print('请正确输入成绩') 

# age = int(input('请输入年龄：'))
# if age < 18 :
#     print('未成年')
# elif age >= 18 and age <= 60 :
#     print('青壮年')
# else :
#     print('老年')

# age = int(input('请输入年龄：'))
# if age < 18 :
#     print('未成年')
# # elif age >= 18 and age <= 60 :
# elif 18 <= age <= 60 : # and 简写方式
#     print('青壮年')
# else :
#     print('老年')

# 石头剪刀布 小游戏
import random   # 调用随机数库
wanjia = int(input('请输入你的手势（0 表示 石头，1 表示 剪刀，2 表示 布）：'))
diannao = random.randint(0,2)
print(diannao)
if (wanjia == 0 and diannao == 1)or(wanjia == 1 and diannao == 2) or (wanjia == 2 and diannao ==0):
    print('你赢了')
elif wanjia == diannao:
    print('平局')
else :
    print('你输了')

