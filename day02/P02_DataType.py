# 可以使用分隔符
# num1 = 1_000_000
# print(num1) # 1000000

# Type与isinstance的区别
# 区别在于，Type不认为子类与父类类型相同
# isinstance 认为子类与父类类型相同
# num1 = True
# num2 = 10
# print(type(num1))   # <class 'bool'>
# print(type(num2))   # <class 'int'>
# print(type(num1)==type(num2)) # False
# print(isinstance(num1,int)) # True ,Python3中，bool是int的子类
# print(isinstance(num2,int)) #True

#~~~~~~~~~~~浮点~~~~~~~~~~~
# num1 = 0.1
# num2 = 0.2
# print(num1+num2) #0.30000000000000004
# # 采用decimal类型精确计算
# from decimal import Decimal
# num3 = Decimal('0.1')
# num4 = Decimal('0.2')
# print(num3+num4) # 0.3
# # 采用科学计算法
# num5 = 3.14e5 # 314000.0
# print(num5)
#~~~~~~~~~~~bool~~~~~~~~~~~
# bool1 = True
# bool2 = False
# print(bool1,bool2) # True False
#
# print(bool1 == 1) # True
# print(bool2 == 0) # True
# # is 是比较两个对象的身份(即两者是否为同一个对象，内存中地址是否一样)不是比较两个具体的值
# print(True is 1) # False
# print(False is 0) # False
# 以下都能解释为False
# print(bool(False))
# print(bool(None))
# print(bool(0))
# print(bool(0.0))
# print(bool(0j))
# print(bool(''))
# print(bool([]))
# print(bool(()))
# print(bool({}))
# print(bool(set()))

#~~~~~~~~~~~str~~~~~~~~~~~
# 单引号双引号都是字符串。都能识别转义符，双引号中能包含单引号，单引号中能包含双引号
str1 = 'This is a "string"'
str2 = "This is a 'string' too"
print(str1) # This is a "string"
print(str2) # This is a 'string' too
# 也可以使用三引号，三引号实现所见即所得
str3 = """
create table 
a string,
b string,
c string"""
print(str3)





