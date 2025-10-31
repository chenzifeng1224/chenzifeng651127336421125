import os
import re

# 设置要处理的目录
directory = 'C:/Users/34733/Downloads/GIF'

# 遍历目录中的所有文件
for filename in os.listdir(directory):
    # 使用正则表达式匹配文件名模式
    match = re.match(r'Scene_ne_cene(\d+)\.mp4', filename)
    if match:
        # 提取数字部分
        number = match.group(1)
        # 重新构建新的文件名
        new_filename = f'Scene_{number}.mp4'
        # 构建旧的和新文件的完整路径
        old_file = os.path.join(directory, filename)
        new_file = os.path.join(directory, new_filename)
        # 重命名文件
        os.rename(old_file, new_file)
        print(f'Renamed "{old_file}" to "{new_file}"')


'''
脚本解释：

'''
