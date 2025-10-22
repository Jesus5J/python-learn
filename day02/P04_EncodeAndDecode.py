"""
    该案例演示了字符的编码以及解码
        编码：
        解码：
"""

# 创建一个 字符串类型数据
str1 = '你好中国'
print(str1) # 你好中国
print(type(str1)) # <class 'str'>

# 将字符串数据类型转换为字节型数据的过程成为编码 encode，需要指定编码类型
byte1 = str1.encode(encoding='utf-8')
# 4个字符转换为了12个字节, 说明一个汉字占用3个字节
print(byte1) # b'\xe4\xbd\xa0\xe5\xa5\xbd\xe4\xb8\xad\xe5\x9b\xbd'
# 此时的数据类型变成字节类型
print(type(byte1)) # <class 'bytes'>

# 在进行编码集使用时,一定要注意,编码和解码的编码集得保持一致,否则报错.
# 'utf-8' codec can't decode byte 0xc4 in position 0: invalid continuation byt
byte2 = str1.encode(encoding='gbk')
print(byte2)
print(type(byte2))

# 将字节型数据转换为字符型数据的过程称为解码 decode
str2 = byte1.decode(encoding='utf-8')
print(str2) # 你好中国
print(type(str2)) # <class 'str'>