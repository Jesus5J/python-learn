from functools import lru_cache
@lru_cache()
def fun(n):
    if n == 0 or n == 1:
        return 1
    match n:
        # case 10:
        #     return
        # case 100:
        #     return
        case _:
           return n * fun(n-1)


print(fun(100))

"""
    编写一个能够计算 100 以内阶乘的函数，已知 60% 的人经常计算 10 和 100 的阶乘，请在此前提下优化阶乘函数
"""
def _update_stats(self,n):
    self.stats[n] = self.usage_stats.get(n,0)+1

def factorial(self, n):
    """优化的阶乘计算函数"""
    if n < 0:
        raise ValueError("阶乘不能为负数")
    self._update_stats(n)

