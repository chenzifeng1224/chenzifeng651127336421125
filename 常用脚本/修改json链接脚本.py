import re
'''
脚本说明：可以修改顺序的 “scene_id: 5” 后面的这个值，与图片后面的这个数字对应 xxxx_5.gif  ，只要替换里面的 json数据  ，可以修改 “scene_id” 从什么时候开始
'''
# 原始的JSON数据
json_data = {
    "scenetype": 1000,
    "resourcesid": 165,
    "scene_show_mode": "gif",
    "sceneinfo": [
        # 这里放上你提供的JSON数据
         {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_1.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_1.gif",
                            "scene_id": 1
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        }, {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_1.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_1.gif",
                            "scene_id": 1
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        }, {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_1.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_1.gif",
                            "scene_id": 1
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        }, {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_1.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_1.gif",
                            "scene_id": 1
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_5.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_5.gif",
                            "scene_id": 5
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_10.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_10.gif",
                            "scene_id": 10
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_11.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_11.gif",
                            "scene_id": 11
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_8.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_8.gif",
                            "scene_id": 8
                        },
                        {
                            "url": "https://hellofairyapp.s3.amazonaws.com/29029/165/29029_19.gif",
                            "cdnurl": "https://d225sgx93xedrp.cloudfront.net/29029/165/29029_19.gif",
                            "scene_id": 19
                        } 
    ]
}

# 从100开始顺序累加的值
start_value = 100

# 遍历sceneinfo列表，修改scene_id和url中的数字
for item in json_data["sceneinfo"]:
    # 修改scene_id的值为从100开始顺序累加的值
    item["scene_id"] = start_value
    start_value += 1

    # 根据scene_id修改url中的数字
    item["url"] = re.sub(r'_\d+', '_' + str(item["scene_id"]), item["url"])
    item["cdnurl"] = re.sub(r'_\d+', '_' + str(item["scene_id"]), item["cdnurl"])

# 打印修改后的JSON数据
print(json_data)
