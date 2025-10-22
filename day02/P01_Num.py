"""
    该案例演示了整数数字不同进制的表示形式
        二进制
        八进制
        十进制
        十六进制
"""
# 十进制
dec = 10
# 二进制 以0b开头
binary_number = 0b1010
# 八进制 以0o开头
octal_number = 0o12
# 十六进制 以0x开头
hex_number = 0xA

print(dec)
print(binary_number)
print(octal_number)
print(hex_number)
print("~~~~~~~~~~~~")
print("十进制数为：",dec)
print("转换为二进制数为：",bin(binary_number))
print("转换为八进制数为：",oct(octal_number))
print("转换为十六进制数为：",hex(hex_number))
