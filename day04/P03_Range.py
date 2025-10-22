"""
    演示range函数循环
"""
# 遍历数列
# range([start,] stop[, step]) 函数可以生成数列，它返回一个可迭代对象
# range(m,n) 表示[m,n+1]
# 遍历range数列，默认从0开始
for i in range(1,10):
    print(i)

# 指定数列范围，从10开始到-10，步长为-3
# for i in range(10,-10,-3):
#     print(i,end = ' ')
