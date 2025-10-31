import openpyxl

# 创建一个新的工作簿
workbook = openpyxl.Workbook()

# 获取活动工作表，默认第一个工作表
sheet = workbook.active
sheet.title = "数据表"

# 写入标题行
sheet["A1"] = "姓名"
sheet["B1"] = "年龄"
sheet["C1"] = "职业"

# 写入数据行
sheet.append(["张三", 25, "程序员"])
sheet.append(["李四", 30, "设计师"])

# 保存工作簿
print('文件保存中...')
workbook.save("123.xlsx")
print('文件已保存.')