from bs4 import BeautifulSoup 
import json 
import os 
import re 
 
# 核心清洗函数（覆盖所有数据节点）
def sanitize_data(data):
    if isinstance(data, dict):
        return {
            re.sub(r'[\x00-\x1F\\]',  '', k): sanitize_data(v)
            for k, v in data.items() 
        }
    elif isinstance(data, list):
        return [sanitize_data(item) for item in data]
    elif isinstance(data, str):
        return re.sub(r'[\x00-\x1F\\]',  '', data)
    else:
        return data 
 
def parse_dom_node(node):
    """DOM节点解析器（六层过滤）"""
    # 1. 标签名清洗 
    tag_name = re.sub(r'[\x00-\x1F\\]',  '', node.name)  if node.name  else None 
    
    # 2. 属性键值清洗 
    attrs = {}
    for k, v in node.attrs.items(): 
        # 2.1 键名清洗 
        clean_key = re.sub(r'[\x00-\x1F\\]',  '', str(k))
        # 2.2 值清洗（适配多类型值）
        if isinstance(v, list):
            clean_val = [re.sub(r'[\x00-\x1F\\]', '', str(i)) for i in v]
        else:
            clean_val = re.sub(r'[\x00-\x1F\\]',  '', str(v))
        attrs[clean_key] = clean_val 
    
    # 3. 子节点递归清洗 
    children = []
    for child in node.children: 
        if child.name: 
            children.append(parse_dom_node(child)) 
        elif child.strip(): 
            cleaned = re.sub(r'[\x00-\x1F\\]',  '', child.strip()) 
            if cleaned:
                children.append({"type":  "text", "content": cleaned})
    
    return {"tag": tag_name, "attrs": attrs, "children": children}
 
class AtomicEncoder(json.JSONEncoder):
    """原子级反斜杠清除编码器"""
    def encode(self, obj):
        # 生成初始JSON 
        json_str = super().encode(obj)
        
        # 1. 删除所有反斜杠 
        json_str = json_str.replace('\\',  '')
        
        # 2. 结构修复（处理因删除导致的格式错误）
        json_str = re.sub(r'(?<!:)"(\w+)"(?=:)',  r'\1', json_str)  # 键名引号处理 
        json_str = re.sub(r'(?<=[^"])"(?=[^"])',  r'\"', json_str)  # 游离引号转义 
        
        return json_str 
 
def html_to_json(html_path, output_path):
    try:
        with open(html_path, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(),  'html.parser') 
 
        # 构建文档树并全局清洗 
        document = sanitize_data({
            "doctype": soup.original_encoding, 
            "root": parse_dom_node(soup.html)  if soup.html  else None 
        })
 
        os.makedirs(os.path.dirname(output_path),  exist_ok=True)
 
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump( 
                document,
                f,
                indent=2,
                ensure_ascii=False,
                cls=AtomicEncoder 
            )
 
        # 二次校验 
        with open(output_path, 'r+', encoding='utf-8') as f:
            content = f.read() 
            if '\\' in content:
                content = content.replace('\\',  '')
                f.seek(0) 
                f.write(content) 
                f.truncate() 
 
        print(f"✅ 反斜杠清除认证通过 | 输出文件：{os.path.abspath(output_path)}") 
 
    except Exception as e:
        print(f"❌ 错误：{str(e)}")
 
if __name__ == "__main__":
    HTML_FILE = r'D:/File/2282.html' 
    OUTPUT_JSON = r'D:/File/AAA.json' 
    html_to_json(HTML_FILE, OUTPUT_JSON)