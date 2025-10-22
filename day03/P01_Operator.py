"""
   演示运算符
"""
# ~~~~~~~~算数运算符~~~~~~~~~
num1 = 10
num2 = 4
# # +	加
# print(num1 + num2)
# # -	减、或取负
# print(num1 - num2)
# # *	乘
# print(num1 * num2)
# # /	除
# print(num1 / num2) # 2.5
# # //	整除，除后向下取整
# print(num1 // num2) # 2
# # %	模，返回除法的余数
# print(num1 % num2) # 2
# # **	幂
# print(num1 ** num2) # 10000

# ~~~~~~~~赋值运算符~~~~~~~~~
# =	赋值
num1 = 5
# +=	加法赋值
# num1 += 5 ==> num1 + 5 = 10
# -=	减法赋值
# num1 -= 5 ==> num1 - 5 = 0
# *=	乘法赋值
# num1 *= 2 ==> num1 * 2 = 10
# /=	除法赋值
# num1 /=2 ==> num1 / 2 = 2.5
# //=	整除赋值
# num1 //=2 ==> num1 //2 = 2
# %=	模赋值
# num1 %=2 ==> num1 %2 = 1
# **=	幂赋值
# num1 **=2 ==> num1^2 = 25
# :=	海象运算符，在表达式中同时进行赋值和返回赋值的值。Python3.8 版本新增
# print((num2 := num1 *2)>num1)
# ~~~~~~~~比较运算符~~~~~~~~~
# num1 = 10
# num3 = 'abc'
# print(num1 > num3)
# -------------逻辑运算符---------------
# and 与，描述的是并且的关系，参与运算的两个数同时true，表达式返回true  x and y，若x为False返回的x值，否则返回y的值
# or 或， 描述的是或者的关系，参与运算的两个数只要有一个true，表达式返回true， x or y，若x为true返回x的值，否则返回y的值
# not 非，not x，若x为True返回False，若x为False返回True
# b1 = False
# b2 = True
# b3 = True
# print(b1 and b2) # False
# print(b1 or b2) # True
# print(not(b1)) # True
# print(5 and 8) # 8 非0表示True，0表示False
# print(0 and 8) # 0
# print(5 or 8) # 5 返回满足的那个
# print(0 or 8) # 8
# print(not(5)) # False
# print(b1 or b2 and b3)
# -------------位运算符---------------
# num1 = 17
# num2 = 13
#
# print(f"正数与运算: {num1} & {num2}")
# print(f"{num1:3} : {num1:08b}")
# print(f"{num2:3} : {num2:08b}")
# print(f"{num1 & num2:3} : {num1 & num2:08b}")
# print()
# -------------成员运算符---------------
# num6 = 1
# num7 = 20
# test_list = [1,2,3,4,5]
# print(test_list)
# print(num6 in test_list) # True 判断1是不是列表中的的成员
# print(num7 not in test_list) # True
# -------------身份运算符---------------
# m = 20
# n = 20
# q = 30
# print(m is n) # True 判断m和n在内存中是否指向同一个地址
# print(n is q) # False
# print(n is not q) # True
# # id() 用于获取对象在内存中的地址
# print(id(m) == id(n)) # True
#
# print("-" * 30) # 分割线
# -------------is和==的区别---------------
# a = [1,2,3]
# b = a # 此时a和b指向同一个地址
#
# print(b is a) # True
# print(b == a) # True
#
# b = a[:] # 表示对a进行浅拷贝，生成一个新对象b，内容与a完全相同
# print(b)
# print(b is a) # False 说明is判别的是地址是否相同
# print(b == a) # True  说明==判别的是内容是否相同

import sys;print(sys.path)

# import sys
# for i in sys.path:
#     print(i)
