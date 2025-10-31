import os
import re

# 将16进制颜色（0xAABBGGRR）改为 RGB 放数组里

def convert_color(match):
    """将0xAABBGGRR颜色转换为[RR, GG, BB]格式"""
    hex_str = match.group(1).lower().zfill(8)  # 确保8位长度
    rr = int(hex_str[6:8], 16)
    gg = int(hex_str[4:6], 16)
    bb = int(hex_str[2:4], 16)
    return f'[{rr}, {gg}, {bb}]'

def process_file(file_path):
    """处理单个文件"""
    with open(file_path, 'r+', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
        # 查找数组起始位置
        start = content.find('{')
        if start == -1:
            return
        
        # 匹配完整的大括号结构（支持嵌套）
        level = 1
        end = start + 1
        while end < len(content) and level > 0:
            if content[end] == '{': level += 1
            elif content[end] == '}': level -= 1
            end += 1
        
        if level != 0:
            return  # 括号不匹配
        
        # 提取并转换数组内容
        array_content = content[start:end]
        
        # 转换所有颜色值
        converted = re.sub(
            r'0x([0-9a-fA-F]{8})', 
            convert_color, 
            array_content,
            flags=re.IGNORECASE
        )
        
        # 转换大括号为方括号
        converted = converted.replace('{', '[').replace('}', ']')
        
        # 格式化逗号和缩进
        formatted = re.sub(r'$$\s+', '[', converted)  # 去除左括号后空格
        formatted = re.sub(r'\s+$$', ']', formatted)  # 去除右括号前空格
        formatted = re.sub(r'\s*,\s*', ', ', formatted)  # 规范逗号间距
        
        # 覆盖写入文件（完全替换原内容）
        f.seek(0)
        f.truncate()
        f.write(formatted)

def main(root_dir='.'):
    """遍历目录处理所有.c文件"""
    for root, _, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.c'):
                path = os.path.join(root, file)
                try:
                    process_file(path)
                    print(f'成功转换: {path}')
                except Exception as e:
                    print(f'转换失败 [{path}]: {str(e)}')

if __name__ == '__main__':
    # 使用示例（替换为实际路径）
    main(r'C:/Users/34733/Downloads/16进制提取')