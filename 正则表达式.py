import re
def is_calid_email(email):
    """
    检查提供的电子邮件地址是否符合基本的格式要求。

    参数:
    email: 待检查的电子邮件地址，为字符串类型。

    返回值:
    返回布尔值。如果电子邮件地址符合指定的模式，则返回True；否则返回False。
    """
    pattern = r'^[a-zA-z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-X]{2,}$'  # 定义电子邮件地址的正则表达式模式
    if re.match(pattern, email):  # 使用正则表达式匹配电子邮件地址
        return True
    else:
        return False
    
# 定义一个函数，判断给定的电子邮件地址是否有效
def is_valid_email(email: str) -> bool:
    # 导入re模块，用于正则表达式操作
    import re
    # 电子邮件的正则表达式模式
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # 使用正则表达式匹配给定的电子邮件地址
    if re.match(pattern, email):
        return True
    else:
        return False

# 测试用例
test_emails = ['example@gmail.com', 'exampel@gmail.1c', 'exampel@.com', 'exampel@gmail.c', 'exampel@gmail@com']
# 遍历测试用例并输出结果
for email in test_emails:
    print(f'{email}: {is_valid_email(email)}')



