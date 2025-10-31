import os

'''
需求：将源文件夹中的文件名中的下划线后面的部分替换为固定前缀，
例如：原文件名为：123_456.png，替换后为：gs_456.png
'''

# 源文件夹路径
source_folder = "C:/Users/34733/Downloads/GIF"

# 遍历源文件夹中的文件
for filename in os.listdir(source_folder):
    # 查找下划线的位置
    index = filename.find("_")
    if index != -1:
        # 获取下划线后面的部分
        suffix = filename[index+1:]
        # 构造新的文件名,如下，需要带上下划线
        new_filename = "964964_" + suffix
        # 源文件的完整路径
        source_path = os.path.join(source_folder, filename)
        # 新文件的完整路径
        new_path = os.path.join(source_folder, new_filename)
        # 重命名文件
        os.rename(source_path, new_path)
        print(f"Renamed {filename} to {new_filename}")