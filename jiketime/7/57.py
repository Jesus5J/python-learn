# 定义一个类
# class Coffee:
#     water = 0
#     milk = 0
#
#     def addWater(self):
#         self.hotwater = 1
#
# mocha = Coffee()
# mocha.addWater()
"""
class Klass1:
    @classmethod
    def funcs(cls):
        print("Class method")
Klass1.funcs() # Class method
"""
# class Klass:
#     @property
#     def func(self):
#         return self.__varName
#     @func.setter
#     def func(self,varValue):
#         self.__varName = varValue
#
# Klass = Klass() # 实例化
# Klass.func = "123" # 给属性化后的func赋值
# print(Klass.func) # 调用属性化后的func获取返回值

class Klass:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def information(self):
        print(self.name)
        print(self.age)

klass = Klass("Jack",18)
klass.information()

