import os

# 定义文件夹路径，你需要将这里替换为实际的文件夹路径
folder_path = 'D:/File/downloads/260'

# 定义要添加的前缀
prefix = "inParallel40_"

# 遍历文件夹
for root, dirs, files in os.walk(folder_path):
    for file in files:
        if file.endswith('.gif'):
            # 获取文件的完整路径
            old_file_path = os.path.join(root, file)
            # 构建新的文件名
            new_file_name = prefix + file
            new_file_path = os.path.join(root, new_file_name)
            # 重命名文件
            os.rename(old_file_path, new_file_path)






'''
加固定前缀的功能，可以方便地批量改名，例如 100.gif 改为 inParallel40_100.gif
'''