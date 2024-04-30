# class Animal:
#     def speak(self):
#         print("The animal makes a sound.")

# class Dog(Animal):
#     def speak(self):
#         print("Woof!")

# class Cat(Animal):
#     def speak(self):
#         print("Meow!")

# animals = [Dog(), Cat()]
# for animal in animals:
#     animal.speak()  # 输出取决于animal的实际类型




# try:
#     # 可能引发异常的代码
#     num = int(input("请输入一个整数: "))
#     result = 10 / num
#     print("结果:", result)
# except ValueError as e:
#     print("请输入整数，以下是具体错误", e)

# try:
#     # 可能抛出任何类型异常的代码
#     some_unknown_function()
# except Exception as e:
#     print(f"发生了一个未知错误: {type(e).__name__} - {str(e)}")
#     print("发生了一个未知错误",e)


