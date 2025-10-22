"""
    测试文件编码
"""
# GBK存入
# file = open('demo_GBK.txt',mode='w',encoding='GBK')
# file.write("人生苦短，我用python")
# file.close()

file = open('demo_GBK.txt',mode='r',encoding='GBK')
print(file.readlines())
file.close()