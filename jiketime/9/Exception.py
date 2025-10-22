# 内置错误
# 1/0
"""
ZeroDivisionError: division by zero
"""
# num = 1
# num2 = 0
# try:
#     1 / 0
# except ZeroDivisionError as e:
#     print("上一段程序有异常")
#     print(e)

"""
    自定义异常
"""
class MyException(Exception):
    def __init__(self,message):
        self.message = message

    @property
    def msg(self):
        return f"名字不允许使用：{self.message}"

name = "jerry"
try:
    if name == "jerry":
        raise MyException(name)
except MyException as e:
    print(e.msg)

"""
在 Python 下载网络资源过程中，如果出现了连接超时，你要如何通过异常捕获检测连接超时，并用什么样的方式告知调用者呢？
"""