'''
功能：
1. 添加联系人
2. 删除联系人
3. 修改联系人信息
4. 查找联系人
5. 显示所有联系人
6. 保存联系人
'''
from contact import Contact 
class AddressBook:
    def __init__(self):
        # 定义一个列表，用于保存联系人信息
        self.contact_list = []

    def load_contact(self):
        pass

    # 定义class静态方法，显示帮助信息
    @staticmethod
    def show_help():
        print("请选择以下操作：")
        print("1. 添加联系人")
        print("2. 删除联系人")
        print("3. 修改联系人信息")
        print("4. 查找联系人")
        print("5. 显示所有联系人")
        print("6. 保存联系人")
        print("7. 退出程序")

    # 定义添加联系人函数
    def add_contact(self):
        # 提示用户输入资料
        name = input('请输入联系人姓名：')
        age = int(input('请输入联系人年龄：'))
        mobile = int(input('请输入手机号:'))

        # Student类的实例化
        contact = Contact(name, age, mobile)
        self.contact_list.append(contact)
        print('联系人添加成功')

    # 定义删除联系人函数
    def delete_contact(self):
        pass
    # 定义更新联系人函数
    def update_contact(self):
        pass
    # 定义查询联系人函数
    def inquire_contact(self):
        pass
    # 定义显示联系人函数
    def  show_contact(self):
        pass
    # 定义保存联系人函数
    def save_contact(self):
        pass



    # 定义一个 run 方法，用于实现各个功能调用
    def run(self):
        # 先调用联系人加载方法，加载所有联系人信息，然后保存到 load_contact 属性中
        self.load_contact()
        # 显示帮助信息，提示用户输入要实现的功能编号
        while True:
            self.show_help()
            try:
                # 接收用户输入的编号
                choice = int(input("请输入要实现的功能编号："))
                # 根据用户输入的编号，实现不同的功能
                if choice == 1:
                    self.add_contact()
                elif choice == 2:
                    self.delete_contact()
                elif choice == 3:
                    self.update_contact()
                elif choice == 4:
                    self.inquire_contact()
                elif choice == 5:
                    self.show_contact()
                elif choice == 6:
                    self.save_contact()
                elif choice == 7:
                    print('已退出程序')
                    break
                else:
                    print("序号输入有误，请重新输入")
            except  ValueError:
                print("格式输入错误，请重新输入")
  