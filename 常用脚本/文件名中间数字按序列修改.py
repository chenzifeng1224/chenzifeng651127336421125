import os

# 修改文件名
def rename_files(path):
    # 获取文件列表
    file_list = sorted(os.listdir(path))
    # 计数器
    count = 100

    # 遍历文件列表
    for file_name in file_list:
        # 判断是否为文件
        if os.path.isfile(os.path.join(path, file_name)):
            # 获取文件名和后缀
            base_name, extension = os.path.splitext(file_name)
            # 判断后缀是否为.bin
            if extension == '.bin':
                # 设置新文件名
                new_name = f"Mrgb{count}.bin"
                # 计数器自增
                count += 1
                # 重命名文件
                os.rename(os.path.join(path, file_name), os.path.join(path, new_name))
                # 打印重命名信息
                print(f"原名称 {file_name} 新名称 {new_name}")

# 替换为你的文件所在目录
folder_path = r"D:/文件/gif_Loca"
# 调用重命名函数
rename_files(folder_path)

'''
--------------------------------------------
os.path 子模块：
    os.path.abspath(path): 返回path的绝对路径。
    os.path.basename(path): 返回path的最后一部分（文件名）。
    os.path.dirname(path): 返回path的目录部分。
    os.path.exists(path): 检查路径是否存在。
    os.path.isfile(path): 检查路径是否为一个普通文件。
    os.path.isdir(path): 检查路径是否为一个目录。
    os.path.join(path1[, path2[, ...]]): 将多个路径组合成一个完整路径。
    os.path.getsize(path): 返回指定文件的大小（以字节为单位）。
    os.path.split(path): 将路径分割成目录和文件名两部分返回。
    os.path.splitext(path): 分割路径的扩展名和基名。
文件和目录操作：
    os.open(file, flags[, mode]): 打开一个文件，返回一个文件描述符。
    os.close(fd): 关闭由fd指定的文件描述符。
    os.read(fd, length): 从fd指定的文件描述符读取长度为length的数据。
    os.write(fd, data): 向fd指定的文件描述符写入数据。
    os.rename(src, dst): 重命名src为dst。
    os.remove(path): 删除指定的文件。
    os.rmdir(path): 删除指定的空目录。
    os.mkdir(path[, mode]): 创建一个新的目录。
    os.makedirs(name[, mode]): 创建一个完整的路径，包括任何必要的中间目录。
    os.listdir(path): 返回指定目录下的文件和子目录列表。
    os.chmod(path, mode): 改变指定文件或目录的权限。

'''

