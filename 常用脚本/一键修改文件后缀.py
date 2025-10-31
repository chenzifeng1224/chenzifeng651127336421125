import os

# 设置你要修改后缀名的目录
directory = 'C:/Users/34733/Downloads/GIF'

# 设置旧后缀名和新后缀名
old_suffix = '.GIF'
new_suffix = '.gif'

# 遍历目录中的所有文件
for filename in os.listdir(directory):
    # 如果文件有旧的后缀名
    if filename.endswith(old_suffix):
        # 构建新的文件名
        new_filename = filename[:-len(old_suffix)] + new_suffix
        # 获取旧文件的完整路径
        old_file = os.path.join(directory, filename)
        # 获取新文件的完整路径
        new_file = os.path.join(directory, new_filename)
        # 重命名文件
        os.rename(old_file, new_file)
        print(f"Renamed '{old_file}' to '{new_file}'")

print("修改完成")
