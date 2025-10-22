"""
    演示集合
"""
# # 集合的创建
# set1 = {1,2,3}
# set2 = set([1,2,3]) # 使用set()函数从列表创建集合
# set3 = set() # 空集合
# set4 = {i for i in range(10) if i % 2 == 0} # 通过集合推导式创建集合
# print(set4)
#
# # 集合添加元素
# set1 = {1,2,3}
# set1.add(4)
# print(set1) # {1, 2, 3, 4}
#
# # 集合删除元素
# set1 = {1,2,3}
# set1.remove(1)

# # 检查成员是否为集合中元素
# set1 = {1, 2, 3}
# print(2 in set1) # True
#
# # 获取集合长度
# set1 = {1, 2, 3, 4, 5}
# print(len(set1)) # 5

# 求集合中元素的最大值、最小值、加和
# set1 = {1, 2, 3, 4, 5}
# print(max(set1)) # 5
# print(min(set1)) # 1
# print(sum(set1)) # 15

# 遍历集合
# set1 = {1, 2, 3, 4, 5}
# for item in set1:
#      print(item)

# set.update(x)	添加元素，x可以为列表、元组、字符串、字典等可迭代对象
set1 = {1, 2, 3}
set1.update({4, 5, 6})
print(set1) # {1, 2, 3, 4, 5, 6}

