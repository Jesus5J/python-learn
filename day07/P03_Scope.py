"""
    演示作用域
"""

# 内建作用域 python 本身提供使用，在所有模块中的任意位置都可以访问
a = int("10")

# 全局作用域 在当前模块中都能访问
b = 20

def outer():
    # 嵌套作用域 在闭包函数中访问
    c = 30
    e = 40
    def inner():
        # 局部作用域 只能在当前函数中访问
        d = 40
        print(a, b, c, d,e)
    return inner

in_func = outer()
objs = in_func.__closure__
print(objs[0].cell_contents)
print(objs[1].cell_contents)
# print(objs)

def test():
    msg = "hello"

print(msg)