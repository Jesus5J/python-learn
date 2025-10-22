"""
    演示函数嵌套调用
"""

def fun_a():
    print("\t函数 A 开始执行")
    print("\t函数 A 执行中...")
    print("\t函数 A 结束执行")

def fun_b():
    print("函数 B 开始执行")
    print("函数 B 执行中...")
    fun_a()
    print("函数 B 执行中...")
    print("函数 B 结束执行")

fun_b()

"""
函数 B 开始执行
函数 B 执行中...
	函数 A 开始执行
	函数 A 执行中...
	函数 A 结束执行
函数 B 执行中...
函数 B 结束执行
"""