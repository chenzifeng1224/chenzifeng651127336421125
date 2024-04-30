# 打印字符串类型
# str1 = 'abc'
# str2 = 'hello world'
# print(type(str1))

# 三个引号的 字符串 支持换行
# canshu = '''这是一个可以
# 换行
# 的字符串'''
# print(canshu)

# str1 = "I' my"
# print(str1)

# # 反斜杠转译
# str1 = "I\" my"
# print(str1)

# 字符串输入，如果要参与运算，一定要将input进行字符转换为整型或浮点型
# name = input('请输入你的姓名：')
# age = float(input('请输入你的年龄：'))
# address = input('请输入你的地址：')
# print(name,age,address)

# # 字符串输出（格式化输出）
# print(f'我的名字是：{name}， 年龄是:{age:.4f}, 住址是：{address}')

# 字符串下标,中括号内为需要输出的字符下标，所有字符串都是从0开始，如下陈子枫则下标为012，顺序数字，冒号前面的计入，冒号后面的不计入
# name = '陈子枫'
# 提取1-2的字符串
# print(name[1:3] )

# 字符串切片
# numstr = '0123456789'
# # 切片第一个冒号前后表示范围，第二个冒号后面为步长，步长为1时可以省略不写
# print(numstr[1:5:2])

# 字符串指定返回打印（切片）
# filename = 'chenzifeng.png' 
# # 获取冒号索引下标(指定切割位置)
# index = 10
# # 使用切片截取文件名，简写方式，省略起始位置与结束位置，直接以冒号开头或结束
# name = filename[:index]
# print(f'文件名为：{name}')
# houzhui = filename[index:]
# print(f'文件后缀为：{houzhui}')

# 字符串查找（find）方法 ， 查找到了 就打印出起始字符串下标，没找到就返回 “-1”
# dizhi = 'hubeisheng huanggangshi xishuixian'
# suozaichengshi = 'huanggangshi'
# print(dizhi.find(suozaichengshi))

# 使用 index() 方法查找 “子串”，没有找到就 报错提示 “没有找到子串” ,与find 方法一致
# str1 = 'chen zi feng en'
# substring = 'zi'
# print(str1.index(substring))   # index() 方法是从左开始
# print(str1.rindex(substring))  # rindex() 方法是 从右开始查找

# # count（）函数方法 ,作用：求 子串 在字符串中出现的次数
# str1 = '中华人民共和国 深圳市 龙岗区 坂田街道 岗头人民社区'
# substring = str1.count('人民',1,10)   # 后面的数字表示起止范围
# print(f'人民这个词语出现了几次：{substring}')

# 打印等腰三角形
#初始化行计数器
# i = 1
# while i <= 6:
#     print(' ' * (6-i),end = '')  # 打印 * 号前面的空格

#     j = 1
#     while j <= (2 * i -1):
#         print('*',end = '')
#         j += 1
#     print('')
#     #更新计数器，为下次循环做准备
#     i += 1

# 字符串替换方法 replace()
# str1 = '湖北省 武汉市 武汉区 东湖街道 妖后酒吧'
# print(str1.replace("武汉","汉江"))
# print(str1.replace('武汉','长江',1)) #前面的字符是需要替换的，后面的替换成，1为 替换的次数，如为1则只替换前面第一个

# 字符串切割方法  split()
# str1 = '湖北省-湖南省-四川省-安徽省-江苏省-浙江省'
# print(str1.split('-'))  # 括号内的为 切割分界线，输出的是一个 切割后的列表

'''
字符串拼接方法 ：字符串.join()
'''
# list2 = ['apple','banana','prange']
# print('_'.join(list2))      # 将列表拼接打印

# str10 = '苹果'
# str11 = '桔子'
# print('_'.join([str10,str11])) # 需要将 两个变量放在一个列表中

# capitalize（）方法，作用，把字符串首字母改为大写
# str1 = 'chen_zi_feng'
# print(str1.capitalize()) 

# title() 方法是将所有单词首字母改为大写，单词之间需要加标记识别（如：_ - ,\;）
# str2 ='chen_zi_feng'
# print(str2.title().replace('_',''))  # title() 方法可将所有单次改为首字母大写，下划线是为了让计算机识别是完成的单词分界线，replace()方法是为了替换掉下划线

# lower()将字符串改为 小写 ，upper()改为大写
# username = input('请输入用户名-英文：')
# password = input('请输入密码-英文：')
# print(username.lower())  # 全部改为小写
# print(password.upper()) #全部改为大写

# 多个字符串连接
# str1 = 'hello'
# str2 = 'word'
# result = str1 + ' 123 ' + str2 # 加号表示拼接
# print(result)

# strip() 方法 ，作用：删除字符串两侧空白字符或其它指定字符。
# 语法为str.strip([chars])，其中chars是可选参数，指定要删除的字符，默认为空格或换行符。
# 当chars参数省略时，strip()方法将删除字符串头尾的空格或换行符。
# str1 = '  hello fairy       '
# print(str1.strip())

# str1 = ',. hello fairy  ,.,'
# print(str1.strip(' ,.')) #括号内为 被排除的两侧的指定字符
# print(str1.lstrip(',.')) # 只排除左侧
# print(len(str1)) # len 是打印排除前的字符串长度
# print(str1.rstrip(',.')) # 只排除右侧
# print(len(str1.rstrip(',.'))) # len 方法是打印排除后的字符串长度

# # python 中让字符串对齐的 3中方式
# str30 = '1024'
# # 右边补齐
# print(str30.ljust(15,'0'))
# # 左边补齐
# print(str30.rjust(15,'#'))
# # 两边补齐
# print(str30.center(15,'@'))

'''
以下为字符串的判断方法
'''
# isdigit()：判断字符串是否只由数字组成。
# isalpha()：判断字符串是否只由字母组成。
# isalnum()：判断字符串是否只由字母和数字组成。
# isspace()：判断字符串是否只由空格组成。
# islower()：判断字符串中所有的字母是否都是小写。
# isupper()：判断字符串中所有的字母是否都是大写。
# istitle()：判断字符串是否满足标题格式（每个单词的首字母大写）。
# startswith()：判断字符串是否以指定的子串开头。

# endswith()：判断字符串是否以指定的子串结尾。
# str102 = 'haokan.jpeg'
# print(str102.endswith('.png')) # 这个可以不要，这个是验证而已
# print(str102.isspace())
# if str102.endswith('.png') or str102.endswith('.jpg') or str102.endswith('.gif') or str102.isspace():
#     print('格式正确')
# else:
#     print('格式不正确')

# len()：获取字符串的长度。


# isalpha() 方法，检查字符串是否都为字母，都为字母则返回 true，否则返回 false
# str100 = 'chenzifeng'
# sitr101 = 'chengzifeng1224'
# print(str100.isalpha())
# print(sitr101.isalpha())






