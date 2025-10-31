import os
import colorsys

# 运行此脚本之前，先运行 “提取16进制文件放到数组里.py” 进行预处理，当前脚本是基于此脚本的扩张
# 原 16进制的颜色值如 0xff0000ff 解析为 0xAABBGGRR  （RGB顺序是反的实际为 BGR）

def hex_to_special_h(hex_str):
    """转换十六进制颜色到特殊H值范围"""
    hex_part = hex_str.lstrip('0x').zfill(8)  # 补全8位
    
    # 提取RGB分量
    r = int(hex_part[6:8], 16)
    g = int(hex_part[4:6], 16)
    b = int(hex_part[2:4], 16)
    
    # 判断纯白
    if r == 255 and g == 255 and b == 255:
        return 255
    
    # 判断纯黑
    if r == 0 and g == 0 and b == 0:
        return 254
    
    # 常规颜色转换（HSV 0-359度 -> 0-253）
    h, _, _ = colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)
    return int(round(h * 359 * (253/359)))  # 映射到0-253

def process_file(file_path):
    """处理单个文件并覆盖源文件"""
    print(f"处理文件: {file_path}")
    with open(file_path, 'r+', encoding='utf-8') as f:
        content = f.read()
        
        # 分割并处理每个颜色值
        parts = content.split('"')
        for i in range(1, len(parts), 2):
            if parts[i].startswith('0x'):
                h_value = hex_to_special_h(parts[i])
                parts[i] = str(h_value)
        
        # 重组内容并写入
        new_content = ''.join(parts)
        f.seek(0)
        f.write(new_content)
        f.truncate()

def batch_convert(target_folder):
    """递归处理所有子文件夹中的.c文件"""
    if not os.path.exists(target_folder):
        print(f"错误: 文件夹不存在 - {target_folder}")
        return

    file_count = 0
    for root, _, files in os.walk(target_folder):
        for filename in files:
            if filename.endswith('.c'):
                file_path = os.path.join(root, filename)
                process_file(file_path)
                file_count += 1
    
    print(f"转换完成！共处理文件: {file_count} 个")

if __name__ == '__main__':
    target_folder = 'C:/Users/34733/Downloads/16进制提取'  # 设置为你的实际路径
    batch_convert(target_folder)



    