import os
import re
from glob import glob

# 处理像素画工具导出的 .c 文件 ，转为数组格式 兼容json 

def process_c_file(file_path):
    # 读取文件内容
    with open(file_path, 'r+', encoding='utf-8') as f:
        content = f.read()
        
        # 移除C语言注释
        content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
        
        # 匹配所有数组内容
        array_match = re.search(r'=\s*(\{.*?\});', content, flags=re.DOTALL)
        
        if array_match:
            array_str = array_match.group(1)
            
            # 处理十六进制值并构建JSON数组
            formatted = re.sub(
                r'(0x[0-9a-fA-F]+)',
                r'"\1"',
                array_str
            )
            
            # 移除多余空格和换行
            formatted = re.sub(r'\s+', '', formatted)
            
            # 添加正确的数组格式
            formatted = formatted.replace('{{', '[[').replace('}}', ']]').replace('},{', '],[')
            
            # 写入处理后的内容
            f.seek(0)
            f.write(formatted)
            f.truncate()

def batch_process_c_files(folder_path):
    # 获取所有.c文件
    for c_file in glob(os.path.join(folder_path, '**/*.c'), recursive=True):
        print(f'Processing {c_file}...')
        try:
            process_c_file(c_file)
        except Exception as e:
            print(f'Error processing {c_file}: {str(e)}')

if __name__ == '__main__':
    # 设置要处理的文件夹路径
    target_folder = 'C:/Users/34733/Downloads/16进制提取'
    batch_process_c_files(target_folder)