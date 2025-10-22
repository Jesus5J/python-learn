"""
    演示元组
"""

# 定义元组
# tuple1 = (1, 2, 3)
# tuple2 = (4,)
# # 元组推导式创建元组
# tup_gen = (x for x in range(10))
# print(tup_gen) # <generator object <genexpr> at 0x00000250914E0C40>
# tuple1 = tuple(tup_gen)
# print(tuple1,type(tuple1)) # (0, 1, 2, 3, 4, 5, 6, 7, 8, 9) <class 'tuple'>

# 访问元组
# tuple1 = (100, 200, 300, 400, 500)
# print(tuple1[2]) # 300
# print(tuple1[-1]) # 500
# print(tuple1[2:3]) # (300,)

# 元组相加
# tuple1 = (100, 200, 300)
# tuple2 = ("a", "b", "c")
# print(tuple1 + tuple2) # (100, 200, 300, 'a', 'b', 'c')

# 元组乘法
# tuple1 = (100, 200, 300)
# print(tuple1 * 2) # (100, 200, 300, 100, 200, 300)

# 检查成员是否为元组中元素
# tuple1 = (100, 200, 300, 400, 500)
# print(300 in tuple1) # True

# 获取元组长度
# tuple1 = (100, 200, 300, 400, 500)
# print(len(tuple1)) # 5

# 求元组中元素的最大值、最小值、求和
# tuple1 = (100, 200, 300, 400, 500)
# print(max(tuple1)) # 500
# print(min(tuple1)) # 100
# print(sum(tuple1)) # 1500

# 遍历元组
# tuple2 = (100, 200, 300, 400, 500)
# for e in tuple2:
#     print(e)
#
# for i in range(len(tuple2)):
#     print(tuple2[i])
#
# for i, value in enumerate(tuple2):
#     print(i, value)

# 元组中的内容在内存中不可改变，可以重新赋值
tuple1 = (100,200,300)
print(id(tuple1),tuple1) # 2789547994944 (100, 200, 300)
tuple1 = tuple1 + (1, 2, 3) # 2789547668768 (100, 200, 300, 1, 2, 3)
print(id(tuple1), tuple1)
# 元组中嵌套了可变类型数据，可以被修改
tuple1 = (100,200,[1,2,3,])
tuple1[2].append(4)
print(id(tuple1), tuple1) # 1809923621312 (100, 200, [1, 2, 3, 4])