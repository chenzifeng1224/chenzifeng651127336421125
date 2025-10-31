import os

# 设置要处理的目录
directory = 'C:/Users/34733/Downloads/GIF'

# 设置要添加的后缀
suffix = '.mp4'

# 遍历目录中的所有文件
for filename in os.listdir(directory):
    # 检查文件名是否不包含指定的后缀
    if not filename.endswith(suffix):
        # 构建旧的文件路径
        old_file = os.path.join(directory, filename)
        # 构建新的文件名
        new_filename = filename + suffix
        # 构建新的文件路径
        new_file = os.path.join(directory, new_filename)
        # 重命名文件
        os.rename(old_file, new_file)
        print(f'Renamed "{old_file}" to "{new_file}"')



'''
脚本解释
在原有文件名基础之上添加后缀，
如:
原文件名 test  ,新文件名 test.mp4
原文件名 123.jpg  ,新文件名 123.jpg.mp4

'''




