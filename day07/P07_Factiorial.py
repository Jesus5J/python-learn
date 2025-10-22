"""
    该案例演示了函数的递归
    求一个正数的阶乘
"""
def get_factorial(n):
    if n == 1:
        return 1
    return n * get_factorial(n-1)

print(get_factorial(5))