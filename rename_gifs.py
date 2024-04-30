import os

# 指定要重命名的文件夹路径
folder_path = "C:\\Users\\34733\\Pictures\\GIF\\"

# 获取指定文件夹内的所有文件列表
files = os.listdir(folder_path)

# 过滤出所有GIF文件
gif_files = [file for file in files if file.endswith('.gif')]

# 对GIF文件进行排序，确保按照原顺序重命名
gif_files.sort()

# 重命名文件
for index, file in enumerate(gif_files, start=1):
    # 构建新的文件名
    new_name = f"{index}.gif"
    # 获取原文件的完整路径
    old_file_path = os.path.join(folder_path, file)
    # 获取新文件的完整路径
    new_file_path = os.path.join(folder_path, new_name)
    # 重命名文件
    os.rename(old_file_path, new_file_path)

print("文件重命名完成。")
