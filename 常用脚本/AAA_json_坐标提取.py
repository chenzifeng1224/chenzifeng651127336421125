import json 
 
 #将json文件放到 AAA.json 文件里，并将文件路径改成自己的路径，然后运行即可
file_path = r"D:/File/AAA.json" 
 
try:
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)   # 直接解析文件，避免转义问题 
 
    def find_coordinates(node, result):
        try:
            if isinstance(node, dict):
                if (
                    node.get("name")  == "下标"
                    and node.get("type")  == "INSTANCE"
                    and node.get("isVisible")  is True 
                    and node.get("isLocked")  is False 
                    and node.get("blendMode")  == "PASS_THROUGH"
                    and isinstance(node.get("bound"),  dict)
                ):
                    bound = node["bound"]
                    x = bound.get("x",  0)
                    y = bound.get("y",  0)
                    result.append([x,  y])
                for value in node.values(): 
                    find_coordinates(value, result)
            elif isinstance(node, list):
                for item in node:
                    find_coordinates(item, result)
        except Exception as e:
            print(f"递归错误: {e}")
 
    coordinates = []
    find_coordinates(data, coordinates)
    output = ",".join([f"[{x}, {y}]" for x, y in coordinates])
    print(f"[{output}]")
 
except FileNotFoundError:
    print(f"文件 {file_path} 未找到。")
except json.JSONDecodeError as e:
    print(f"JSON解析错误: {e}")
except Exception as e:
    print(f"未知错误: {e}")