#!/usr/bin/env python3
# yue = 10000
# qukuan = float(input('请输入取款金额|：'))
# if qukuan <= yue :
#     print('取款成功')
#     print(f'剩余余额：{yue - qukuan}')
# else :
#     print('余额不足')

# # 嵌套 if 练习
# vip = input('你是会员吗？（y/n）')
# jine = float(input('请输入金额:'))
# if vip == 'y':
#     if jine > 300 :
#         print('您可以享受 7 折优惠')
#     else:
#         print('可以享受 85 折优惠')
# else :
#     if jine > 300 :
#         print('可享受 9 折优惠')
#     else:
#         print('暂没可用优惠')

# 条件表达式（三元表达式）
# x = int(input('请输入数值1：'))
# y = int(input('请输入数值2：'))
# print(str(x) +'大于等于'+ str(y) if x >= y else str(x) +'小于'+ str(y))


import os
import time
import zipfile

# def guess_password(zip_file, password_length):
#     start_time = time.time()
#     # 设定密码范围
#     for i in range(10**(password_length-1), 10**password_length):
#         password = str(i)
#         # 尝试解压文件
#         try:
#             with zipfile.ZipFile(zip_file, 'r') as zipf:
#                 zipf.extractall(pwd=password)
#             # 打印破解成功的密码并记录破解时间
#             print(f'成功破解密码：{password}')
#             print(f'破解时间：{time.time() - start_time} 秒')
#             return
#         except Exception as e:
#             pass
#     print('未能找到密码')

# if __name__ == "__main__":
#     # 替换为你要破解的 ZIP 文件路径
#     zip_file = 'D:/文件/gif_Loca/34.zip'  
#     guess_password(zip_file, 6)




def guess_password(zip_file, password_length):
    min_password = 10**(password_length-1)
    max_password = 10**password_length - 1
    
    total_passwords = max_password - min_password + 1
    passwords_tried = 0
    
    start_time = time.time()
    
    for password in range(min_password, max_password+1):
        # 尝试解压缩文件，判断密码是否正确
        # ...
        
        passwords_tried += 1
        
        elapsed_time = time.time() - start_time
        estimated_remaining_time = (total_passwords - passwords_tried) * (elapsed_time / passwords_tried)
        
        print(f"已尝试 {passwords_tried}/{total_passwords} 个密码，已用时 {elapsed_time:.2f} 秒，预计剩余时间 {estimated_remaining_time:.2f} 秒")

        # 如果密码正确，退出循环
        # ...

    print("未能找到正确的密码")

if __name__ == "__main__":
    # 替换为你要破解的 ZIP 文件路径
    zip_file = 'D:/文件/gif_Loca/gs_5.zip'  
    guess_password(zip_file, 6)