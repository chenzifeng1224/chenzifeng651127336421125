import os
import requests
from bs4 import BeautifulSoup

# 确保有一个目录来保存下载的GIF文件
output_dir = 'downloaded_gifs'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 目标网站URL
base_url = 'https://www.aigei.com'
url = base_url + '/lib/gif/'

# 发送HTTP请求获取网页内容
response = requests.get(url)
response.raise_for_status()  # 确保请求成功

# 使用BeautifulSoup解析网页内容
soup = BeautifulSoup(response.text, 'html.parser')

# 查找所有图片标签
img_tags = soup.find_all('img')

# 下载每个GIF文件
for img in img_tags:
    # 获取图片的URL
    img_url = img.get('src')
    # 检查img_url是否为None且是否以.gif结尾
    if img_url and img_url.endswith('.gif'):
        # 如果img_url不是绝对路径，则将其转换为绝对路径
        if not img_url.startswith(('http:', 'https:')):
            full_url = base_url + img_url
        else:
            full_url = img_url
        # 获取图片内容的响应
        img_data = requests.get(full_url).content
        # 获取图片名称
        img_name = os.path.basename(full_url)
        # 保存图片
        with open(os.path.join(output_dir, img_name), 'wb') as f:
            f.write(img_data)
            print(f"Downloaded {img_name}")

print("下载完成")
