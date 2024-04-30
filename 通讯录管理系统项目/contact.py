class Contact:
    def __init__(self, name, phone, mobile):
        self.name = name
        self.phone = phone
        self.email = mobile

    # 打印联系人信息
    def __str__(self):
        return f'{self.name}, {self.phone}, {self.email}'
    
