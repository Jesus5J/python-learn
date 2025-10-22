"""
    通过函数修改列表中的元素
    需求：要求函数对列表进行处理，但不希望函数修改原列表
    例如：
        一个列表：list1 = [1,2,3,[100,200,300]]
        定义一个函数，向列表中的子列表后面追加一个新元素400==>list1 = [1,2,3,[100,200,300,400]]
"""
import copy

def change_list(my_list):
    """当前函数演示了deep copy"""
    print(f"函数内修改列表前列表的地址: {id(my_list)},列表中的元素：{my_list}")
    my_list[3].append(400)
    print(f"函数内修改列后前列表的地址: {id(my_list)},列表中的元素：{my_list}")

list1 = [1,2,3,[100,200,300]]
# 浅拷贝 不会为可变对象创建新对象
# list2 = list1.copy()
# 深拷贝 会为可变对象创建新对象
list2 = copy.deepcopy(list1)

# print(id(list2[3])) # 2468569747840
# print(id(list1[3])) # 2468569747840
# change_list(list2)
# print(f"函数外调用定义函数后列表的地址: {id(list2)},列表中的元素：{list2}")

help(change_list)


