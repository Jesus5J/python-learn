"""
    演示字符串中常用的函数
"""

# 将字符串中的old替换成new,如果指定max，则替换不超过max次
str1 = "hello world"
str2 = str1.replace("w","z",1)
print(str2) # hello zorld

# 指定分隔符分隔字符串，默认空白分隔符。可指定最大分隔次数
str1 = "key=k1"
str2 = str1.split("=")
print(str2) # ['key', 'k1']

# 以x作为分隔符，将序列中所有的字符串合并为一个新的字符串
list1 = ["a", "b", "c", "d", "e","f"]
print("-".join(list1)) # a-b-c-d-e-f

# 返回字符串中第一个x的索引值，不存在则返回-1，可指定字符串开始结束范围
str1 = "abcdefg"
print(str1.find("d")) # 3

# 返回字符串中第一个x的索引值，不存在则报错，可指定字符串开始结束范围
str1 = "abcdefg"
print(str1.index("d")) # 3
