import os

'''
脚本示例： 源文件夹内的所有文件，将文件名的前缀新增 “new”，
例如原 12.GIF 改为 new12.GIF
'''


# 要修改的文件夹路径
folder_path = r"D:/File/downloads/260"

# 要修改的前缀字符
prefix = "inParallel40_"

# 遍历文件夹内的所有文件
for file in os.listdir(folder_path):
    # 检查文件是否为文件
    if os.path.isfile(os.path.join(folder_path, file)):
        # 获取文件的原始名称
        original_name = os.path.splitext(file)[0]

        # 修改文件的名称
        new_name = prefix + original_name

        # 重命名文件
        os.rename(os.path.join(folder_path, file), os.path.join(folder_path, new_name))