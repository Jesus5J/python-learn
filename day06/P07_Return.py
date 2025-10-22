"""
    该案例演示了函数的返回值
"""
def func(num1,num2,num3):
    return num1,num2,[num2,num3]

result = func(1,2,3)
print(result,type(result))

# result = sum(1,2)
#
# print(result)

