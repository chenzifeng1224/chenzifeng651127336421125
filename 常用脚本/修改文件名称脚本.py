
'''
操作文件改名，在文件名前面加 前缀 “1_xxx.png”,保留原来的名称
示例： 源文件名：212.gif ; 修改后：1_212.gif ，前缀数字叠加
'''
import os

# 指定文件夹路径
folder_path = "D:/文件/gif_Loca/34/"

# 获取文件夹内所有文件的名称
file_names = os.listdir(folder_path)

# 对每个文件进行重命名
for i, file_name in enumerate(file_names):
    # 构建新的文件名（从1开始递增）
    new_file_name = str(i + 1) + "_" + file_name
    
    # 构建完整的原文件路径和新文件路径
    original_file_path = os.path.join(folder_path, file_name)
    new_file_path = os.path.join(folder_path, new_file_name)
    
    # 重命名文件
    os.rename(original_file_path, new_file_path)