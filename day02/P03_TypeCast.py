"""
    该案例演示类型转换
"""
# # 自动类型转换
# # 小数据类型与大数据类型运算会自动转换为大数据类型
# num1 = 1
# num2 = 3.0
# print(num1+num2) # 4.0
# # 整型相除结果为浮点
# num3 = 9
# num4 = 1
# print(num3/num4) # 9.0
# # 整型与字符串相加会报错，无法进行隐式转化
# num5 = 123
# str1 = "456"
# print(num5+str1) # 报错

# # 显式转换
# # int(x [,base])	将x转换为一个整数，x若为字符串可用base指定进制
# num1 = int("100",2) # 4
# print(num1)
# str1 = "hello world"
# print(str(str1)) # hello world
# print(repr(str1)) # 'hello world'
# # eval(x) 执行x字符串表达式，并返回表达式的值
# print(eval("2+3")) # 5

# ord(x) 将一个字符转换为它的ASCII整数值
str1 = "A"
print(ord(str1))

# chr(x)	将一个整数转换为一个Unicode字符
print(chr(98)) # 98


