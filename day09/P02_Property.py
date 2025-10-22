"""
    演示封装相关的注解
"""
"""
#
class Person:
    def __init__(self, name):
        self.name = name

    # @property
    def eat(self):
        print(f"{self.name} is eating...")

p = Person("张三")
# 注解前调用--> 对象.eat()，括号不能省略;
# 注解后调用--> 对象.eat，括号可省略
p.eat()
"""

# class Person:
#
#     def __init__(self, name):
#         self.__name = name
#
#     @property
#     def name(self):
#         if self.__name == "张三":
#             return self.__name
#         return "heihei"
#
# p = Person("张三")
# print(p.name)
# p.name = "李四" # 报错

"""
class Person:

    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,name):
        self.__name = name

p = Person("张三")
print(p.name)
# 可以实现对类属性的修改
p.name = "李四"
print(p.name) # 李四
"""