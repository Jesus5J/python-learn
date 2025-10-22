"""
    演示嵌套
"""
# 打印99乘法表
# 外层循环表示输出行数，内层循环控制每行输出
for i in range(1,10):
    print("") # 每行输出完后换行
    for j in range(1,i+1):
        print(f"{j} x {i} = {i*j}",end = "\t") # 每行之间的数据制表符间隔