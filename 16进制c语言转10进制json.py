import re
import json

# 读取C语言源文件并提取有效的16进制字符串
with open('C:\\Users\\34733\\Downloads\\New_Piskel.c', 'r') as f:
    c_code = f.read()
    hex_strings = re.findall(r'0x[\da-fA-F]+', c_code)  # 使用正则表达式匹配16进制字符串

# 将16进制字符串转换为10进制数据
hex_values = [int(s, 16) for s in hex_strings]

# 将10进制数据转为JSON格式并写入文件
json_data = {"data": hex_values}
with open('output.json', 'w') as f:
    json.dump(json_data, f)


import re

# 读取C语言源文件并提取有效的16进制字符串
with open('C:\\Users\\34733\\Downloads\\New_Piskel.c', 'r') as f:
    c_code = f.read()
    hex_strings = re.findall(r'0x[\da-fA-F]+', c_code)  # 使用正则表达式匹配16进制字符串

# 将16进制字符串转换为RGBA格式
rgba_values = []
for s in hex_strings:
    r = (int(s, 16) >> 24) & 0xFF
    g = (int(s, 16) >> 16) & 0xFF
    b = (int(s, 16) >> 8) & 0xFF
    a = int(s, 16) & 0xFF
    rgba_values.append([r, g, b, a])

# 输出转换后的结果
print(rgba_values)