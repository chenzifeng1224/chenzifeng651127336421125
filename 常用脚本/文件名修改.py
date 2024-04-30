import os
import shutil

# 定义一个函数来更改文件的前缀
def change_file_prefix(folder_path, old_prefix, new_prefix):
    """
    更改文件夹中所有文件的名称前缀。

    参数：
        folder_path: 文件夹路径。
        old_prefix: 原始前缀。
        new_prefix: 新前缀。
    """

    # 遍历文件夹中的所有文件
    for root, dirs, files in os.walk(folder_path):
        for file_name in files:
            # 检查文件名称是否以原始前缀开头
            if file_name.startswith(old_prefix):
                # 获取旧文件路径
                old_file_path = os.path.join(root, file_name)

                # 计算新文件名称
                new_file_name = new_prefix + file_name[len(old_prefix):]

                # 获取新文件路径
                new_file_path = os.path.join(root, new_file_name)

                # 将旧文件移动到新文件路径
                shutil.move(old_file_path, new_file_path)

# 使用示例
folder_path = "D:/文件/gif_Loca"    # 文件夹路径
old_prefix = "Mrgb"                            # 原始前缀
new_prefix = "151151_"                         # 新前缀

change_file_prefix(folder_path, old_prefix, new_prefix)


'''
shutil 模块中的常用函数包括：
shutil.copy()：复制文件或文件夹。
shutil.move()：移动文件或文件夹。
shutil.rmtree()：删除文件夹及其所有内容。
shutil.copytree()：复制文件夹及其所有内容。
shutil.make_archive()：压缩文件或文件夹。
shutil.unpack_archive()：解压缩文件或文件夹。
'''
