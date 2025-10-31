import os  # 导入os模块，用于处理文件和目录
import shutil  # 导入shutil模块，提供了一些高级的文件操作功能

# 设置要添加的前缀
prefix = "Scene_"  # 定义一个变量prefix，存储要添加的前缀字符串

# 获取目标文件夹中的所有图片文件
image_folder = "C:/Users/34733/Downloads/GIF"  # 设置图片文件夹路径
files = os.listdir(image_folder)  # 列出文件夹中的所有文件和子文件夹
image_files = [f for f in files if f.endswith(".gif")]  # 筛选出所有以.gif结尾的文件，存储在image_files列表中

# 循环处理每个文件，添加前缀
for filename in image_files:  # 遍历筛选出的图片文件列表
    new_name = prefix + filename  # 生成新的文件名，加上前缀
    os.rename(os.path.join(image_folder, filename), os.path.join(image_folder, new_name))  # 使用os.rename方法重命名文件


'''
一键运行即可修改完成所有文件前缀 (添加文件名 前缀)
'''