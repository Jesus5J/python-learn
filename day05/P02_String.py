"""
    该案例演示了字符串操作
"""


# 创建字符串
str1 = "hello world"
str2 = 'hello world'
str3 = """hello
world"""

# 获取字符串切片
# 索引0 ->len(str) 或 len(str) -> -1
# print(str1[0],str1[1],str1[2],str1[3],str1[4],str1[5],str1[6]) # h e l l o   w
# print(str1[-1]) # d
# print(str1[1:5]) # ello
# print(str1[2:]) # llo world
# print(str1[:5]) # hello
# print(str1[:]) # hello world
# print(str1[::-1]) # dlrow olleh
# str2 = str1[:]
# print(id(str1),id(str2)) # 1895364588272 1895364588272

# 字符串相加
str1 = "hello"
str2 = "world"
print(str1+str2)
# 不可变对象
str1[1] = "a"
print(str1) # TypeError: 'str' object does not support item assignment

# 字符串乘法
print(str1 * 2) # hellohello

# 检查成员是否为字符串中元素
print("lo" in str1) # True

# 原始字符串,在字符串前加上r或R
print("hello\nworld")
print(r"hello\nworld") # hello\nworld