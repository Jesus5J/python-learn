# """共享属性也就是将实例属性变成类属性"""
# class MyClass():
#     # 类属性
#     _class_variable = None
#
#     def __init__(self,var):
#         self.get_variable = var
#     @property
#     def get_variable(self):
#         return self._class_variable
#
#     # 描述器，赋值时是给类属性赋值
#     @get_variable.setter
#     def get_variable(self,var):
#         self.__class__._class_variable = var
#
#     def display(self):
#         return self.get_variable
#
# c1 = MyClass(1)
# c2 = MyClass(2)
# c2.get_variable = 3
#
# print(c1.get_variable)
# print(c1.display())

"""适配模式实例"""
# 旧的类使用oneFace方法
class UsbTypeA():
    def getName(self):
        return "TypeA接口"
    def oneFace(self):
        return "单面"
# 新的类升级为doubleFace
class UsbTypeC():
    def getName(self):
        return "TypeC接口"
    def doubleFace(self):
        return "双面"
# 声明一个类作为转接
class Adapter(UsbTypeC):
    def oneFace(self):
        return self.doubleFace()

iface1 = UsbTypeA()
print(iface1.oneFace())
# 由于新的UsbTypeC类没有oneFace方法，只有doubleFace方法
# 通过Adapter类使得UsbTypeC类具有oneFace从而进行兼容
iface2 = Adapter()
print(iface2.oneFace())
