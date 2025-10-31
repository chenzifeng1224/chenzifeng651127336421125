import pandas as pd

# 读取Excel文件
file_path = r"D:\File\Python\output.xlsx"
df = pd.read_excel(file_path)

# 检查每一行是否包含“日本”
japan_movies = df[df.apply(lambda row: '日本' in str(row).lower(), axis=1)]

# 保存为新的Excel文件
new_file_path = r"D:\File\Python\japanese_movies.xlsx"
japan_movies.to_excel(new_file_path, index=False)

print(f"筛选完成，包含‘日本’的关键字行已保存至 {new_file_path}")

