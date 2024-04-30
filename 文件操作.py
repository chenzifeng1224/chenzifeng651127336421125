import os
import time


# 输入要备份的文件名

# oldname = input('请输入要备份的文件名：')

# # 获取文件名中最后一个点号的索引
# index = oldname.rfind('.')
# if index < 0:
# # 截取文件名中点号前面的字符串
#     name = oldname[:index]
#     # 获取文件名中点号后面的字符串
#     postfix = oldname[index:]
#     # 拼接新的文件名
#     newname = name + '[备份]' + postfix
#     # 打印新的文件名
#     print('备份文件名为:', newname)

#     # 打开旧文件，使用rb方法读取旧文件的内容
#     old_f = open(oldname, 'rb')
#     # 打开新文件,使用 wb 方法写入新的文件中
#     new_f = open(newname, 'wb')

#     # 循环读取旧文件的内容，并写入新文件
#     while True:
#         # 每次读取 1024 个字节的内容
#         content = old_f.read(1024)
#         # 如果读取的内容长度为 0，表示已经读取到文件末尾，退出循环
#         if len(content) == 0:
#             break
#         # 将读取的内容写入新文件
#         new_f.write(content)

# # 关闭旧文件和新文件
#     old_f.close()
#     new_f.close()
# else:
#     print('请正确输入文件名')





# # 定义一个函数，用于将图片转换为gif格式
# dir_path = 'D:/文件/gif_Loca'
# # 获取文件路径
# file_path = os.path.join(dir_path,'1.jpg')

# # 获取新文件路径
# new_file_path = os.path.join(dir_path,'8888.gif')
# # 重命名文件
# os.rename(file_path,new_file_path)
# # 打印新文件路径
# print(new_file_path)

# # 等待30秒
# time.sleep(30)
# # 删除新文件
# os.remove(new_file_path)





# 获取当前目录的路径
# current_dir = os.path.abspath('此电脑/TAS-AL00/Internal storage')

# # 初始化已删除空文件的数量
# deleted_files = 0

# # 遍历当前目录及其子目录中的所有文件
# for root, dirs, files in os.walk(current_dir):
#     for file in files:
#         # 获取文件的路径
#         file_path = os.path.join(root, file)

#         # 检查文件是否为空
#         if os.path.getsize(file_path) == 0:
#             # 删除空文件
#             os.remove(file_path)

#             # 增加已删除空文件的数量
#             deleted_files += 1

# # 打印删除空文件的数量
# print("已删除", deleted_files, "个空文件")

# print(os.listdir('../'))

# 定义一个函数用于删除文件夹中的文件
path = 'static'

# 切换到指定目录
os.chdir(path)

# 定义一个变量用于确定是删除还是添加
flag = 2 

for file in os.listdir():  # 遍历当前目录下的文件
    if flag == 1:  # 如果flag等于1
        newname = 'ss-' + file  # 新文件名加上前缀'ss-'
        os.rename(file, newname)  # 重命名文件
    
    elif flag == 2:  # 否则，如果flag等于2
        index = len('ss-')  # 获取前缀'ss-'的长度
        newname = file[index:]  # 将文件名中从索引为index的位置开始的部分作为新文件名
        os.rename(file, newname)  # 重命名文件
    
    else:  # 否则
        print('输入不正确，重新输入')  # 输出提示信息






