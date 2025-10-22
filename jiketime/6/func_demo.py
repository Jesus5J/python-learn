# def foo1 (num1:int,num2:int)-> float:
#     return num1 + num2
#
#
# foo1()
import time
from functools import wraps
# 装饰器
def time_it(func):
    @wraps(func)
    def wrapper():
        start = time.time()
        func()
        stop = time.time()
        print(f"函数执行了:{int(stop - start)} 秒")
    return wrapper

@time_it
def work():
    print("函数开始执行")
    time.sleep(1)
    print("函数结束执行")
work()

print(work.__name__) # 此时work已经变成wrapper了



