"""
    演示列表相关操作
"""

list1 = [100,200,300,400,500]

# print(list1) # [100, 200, 300, 400, 500]
# print(list[2]) # 300
# print(list1[-3]) # 300

# # 列表切片
# # list[start:stop:step]
# #     start:起始位置
# #     stop:结束位置
# #     step:切片步长
# print(list1[0:len(list1)]) # 复制整个列表 也可以这么写list1[:]
# list2 = list1[:]
# print(id(list1),id(list2)) # 2863979237760 2863979544320
# print(list1[2:-1]) # 取索引从2开始到-1(不包含)的元素
# print(list1[::-1]) # 倒序去元素

# # 列表添加元素
# # 下面代码输出none，说明insert是对原有列表进行修改
# print(list1.insert(2,700)) # None
# list1.append(600) # 在列表末尾追加元素
# list1.insert(2,700) # 在列表指定索引位置2追加元素700
# print(list1)

# 列表相加
# list1 = [100, 200, 300]
# list2 = ["a", "b", "c"]
# print(list1 + list2) # [100, 200, 300, 'a', 'b', 'c']

# 列表相乘
# list1 = [100, 200, 300]
# print(list1 * 2) # [100, 200, 300, 100, 200, 300]

# # 修改列表中的元素
# # 通过下标修改
# list1 = [100, 200, 300, 400, 500]
# list1[0] = -1
# print(list1) # [-1, 200, 300, 400, 500]
#
# ## 通过切片修改
# list1[2:4] = ["a", "b", "c"] # 下表2到2修改为 a b c
# print(list1) # [-1, 200, 'a', 'b', 'c', 500]

# # 判断成员是否在列表
# print(300 in list1)
# print(600 in list1)

# # 获取列表长度
# print(len(list1)) # 5
# # 列表最大值
# print(max(list1)) # 500
# # 最小值
# print(min(list1)) # 100
# # 求和
# print(sum(list1)) # 1500

# # 列表元素遍历
# # 直接对列表遍历
# for item in list1:
#     print(item)
# # for循环索引遍历
# for i in range(0,len(list1)):
#     print(i,list1[i])
# # while循环遍历
# index=0
# while index < len(list1):
#     print(index,list1[index])
#     index +=1
# # enumerate()遍历下标和元素
# for i, e in enumerate(list1):
#     print(i,e)

# 删除列表中的元素
# del list1[2] # 删除索引2的元素
# list1.remove(200) # 删除第一次出现的200
# list1.pop(0) # 删除索引0的元素，返回被删除的值

# # 列表嵌套
# list2 = [100,200,300,[500,600,700]]
# # print(list2)
# for i in list2[3:]:
#     print(i)
# # [500, 600, 700]

# 列表推导式，在已存在的可迭代对象的基础上通过运算或者过滤得到新的表
# 基础的列表推导式
# list2 = [i ** 2 for i in range(5)] # 已有的[0,1,2,3,4] 所有元素x2后组成新列表
# print(list2) # [0,2,4,6,8]
#带条件的列表推导式
# list2 = [i for i in range(5) if i % 2 == 0] # 已有的[0,1,2,3,4] 筛选出能被2整除的元素组成新列表
# print(list2) # [0, 2, 4]
# 使用现有列表的列表推导
# list2 = [1,2,3,4,5]
# list3 = [i ** 2 for i in list2] # [1, 4, 9, 16, 25]
# print(list3)
# 包含多个循环的列表推导式
# list2 = [1,2,3]
# list3 = ["a","b","c"]
# list4 = [(i,j)for i in list2 for j in list3]
# print(list4)

# # zip 拉链函数
# list2 = [1,2,3]
# list3 = ["a","b","c"]
# list4 = zip(list2, list3)
# for item in list4:
#     print(item)
# # (1, 'a')
# # (2, 'b')
# # (3, 'c')
list2 = [100,200,600,300,400,500]
# sorted(list[,reverse=True])	返回排序后的新列表，可选降序
# print(sorted(list2,reverse=True)) # [600, 500, 400, 300, 200, 100]
# list2.reverse() # 反转列表中的元素
print(list2.index(100))