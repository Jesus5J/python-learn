"""
    该案例演示封装
"""
# 单下划线
class Person:
    # 属性前缀加下划线视为非公开
    # _home = "earth"
    __home = "earth"

    def __init__(self, name, age):
        self.__name = name # 私有实例属性
        self.age = age

    def __private_method(self):
        print("private method")
    # 方法前缀加下划线视为非公开
    # def _eat(self):
    #     print("eating")
    def __eat(self):
        print("eating")
        print(self.__name) # 类内部可以调用私有属性
# 单下划线非强制，所以属性和方法仍可以调用；双下划线强制，调用即报错
# print(Person.__home) # earth
zs = Person("zs",20)
# zs._eat() # eating
# print(zs.__name) # 报错

# 双下划线若要访问只能通过_类名__x访问
# 访问__home
# print(Person._Person__home) # earth
# print(zs._Person__home) # earth
# zs.__eat() # 报错
zs._Person__eat() # 成功
zs.__private_method # 报错