"""
    该案例演示匿名函数
"""

# 完成一个实现两个数+、-、*、/简单的计算器
def ope1(num1, num2):
    return num1 + num2

def ope2(num1, num2):
    return num1 - num2

def ope3(num1, num2):
    return num1 * num2

def ope4(num1, num2):
    return num1 / num2
# 定义一个计算函数，传入值及操作类型
def cal(num1,num2,ope):
    return ope(num1,num2)
# 调用cal函数，这种是普通函数传参的方式
# print(cal(1, 2, ope1))
# print(cal(1, 2, ope2))
# print(cal(1, 2, ope3))
# print(cal(1, 2, ope4))
#---------------------------------------------------
# lambda函数，在传入的参数时将操作一并传入
def function(a,b,operator):
    return operator(a,b)
# 将下面的函数转换为匿名函数
# def ope1(num1, num2):
#     return num1 + num2
# ==> lambda
# print(function(1, 2, lambda a,b: a+b))
#---------------------------------------------------
# sorted() 函数进行排序
student_list = [{"name": "zhang3", "age": 36}, {"name": "li4", "age": 14}, {"name": "wang5", "age": 27}]
print(sorted(student_list, key=lambda x: x["age"]))

# map() 函数对序列中元素逐一处理
map_result = map(lambda x: x * x, [0, 1, 3, 7, 9])
print(list(map_result)) # [0, 1, 9, 49, 81]

# filter() 函数对序列中元素过滤
filter_result = filter(lambda x: x >= 0, [-0, -1, -3, 7, 9])
print(list(filter_result)) # [0, 7, 9]

# reduce() 函数对序列中元素进行累积
from functools import reduce
reduce_result = reduce(lambda x, y: x * y, [1, 2, 3, 4, 5])
print(reduce_result) # 120