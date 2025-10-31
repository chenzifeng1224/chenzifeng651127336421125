
import os

def rename_files(path):
    i = 441   # 这里可以为开始的数字
    for filename in os.listdir(path):
        if filename.endswith(".gif"):  # 修改后缀名，以匹配你需要修改的文件类型
            os.rename(os.path.join(path, filename), os.path.join(path, str(i) + ".gif"))    # 这里的后缀需要后上面的一致
            i += 1

if __name__ == "__main__":
    path = "C:/Users/34733/Downloads/qw"  # 修改为你需要替换的文件夹路径，注意复制过来的路径的斜杠是反斜杠
    rename_files(path)


'''
这个脚本将会遍历指定路径下的所有文件，并将它们重命名为从1开始的数字，后缀不变。
这里假设你需要修改的文件类型是.jpg，如果需要修改其他类型的文件，可以修改if filename.endswith(".jpg")这一行。
例如： 
源 
ssg.png
154.png
aww.png
改为
1.png
2.png
3.png
xx.png  （遍历）
'''