"""
    该案例演示global和local关键字
"""
# # 函数内未定义var1
# var1 = 100
# def function_a():
#     var1 += 200 # 将var1当做局部变量处理，+=得先定义变量
# function_a() # 报错
#
# # 函数内定义了var1
# var1 = 100
# def function_a():
#     var1 = 200
#     print("var1:", var1)
# print(var1) # 100
# function_a() # var1: 200
# # 函数外var1的值还是100，并未被修改到
# print(var1) # 100
#
# # 函数内定义var1时增加了global声明
# def function_a():
#     global var1
#     var1 = 200
#     print("var1:", var1)
# var1 = 100
# print(var1)
# function_a()
# print(var1) # 执行完function_a函数后外部的var1值也一起改变了

# def function_a():
#     list1[0] = -1000
#     print("list1",list1)
#
# list1 = [1,2,3]
# print(list1) # [1, 2, 3]
# function_a()
# print(list1) # [-1000, 2, 3]

def function_outer():
    var1 = 1
    print(var1)
    def function_inner():
        nonlocal var1 # 在嵌套函数里加入关键字表示var1是外部函数outer的变量
        var1 = 200 # 由于上面关键字，这里修改结果将outer内的变量也修改了
    function_inner()
    print(var1)
function_outer() # var1: 1 -> 200