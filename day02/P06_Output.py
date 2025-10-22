"""
    该案例演示了python的输出
"""
#~~~~~常规输出~~~~~~~
# print("hello world")
# print("hello"+"world")
# name = input("请输入：")
# # 两种方式结果一致
# print("你输入的是："+name)
# print("你输入的是：",name)
#
# # end="\n" 表示换行符结尾
# print("hello,world",end="\n")
# print("abc")
#~~~~~~~格式化输出~~~~~~~
#（1）字符串中使用 % 占位
# %d	十进制整数
# %f	浮点数，%.nf可指定显示小数点后n位
# %s	字符串
int1 = 10
float1 = 3.141
str1 = "int1 = %d, float1 = %.3f"%(int1,float1)
print(str1)
# （2）字符串.format()
int2 = 10
float2 = 3.14159
bool1 = True
# 不设置指定位置，按默认顺序
str2 = "int2 = {},float2 = {},bool1={}".format(int2,float2,bool1)
print("str2:",str2)
# 设置指定位置
str3 = "bool1={2},float2 = {1},int2 = {0}".format(int2,float2,bool1)
print("str3:",str3)
# 设置参数
str4 = "int2 = {i2},float2 = {f2},bool1={b2}".format(i2=int2,f2=float2,b2=bool1)
print("str4:",str4)
# （3）数字格式化
"""
    *：以 * 填充空白，不写则默认以空格填充。
    ^：可选 < 、 ^ 、 > ，分别是左对齐、居中、右对齐。
    20：数字总宽度为20，数字长度不足20则进行填充。
    ：可选 , 和 _ ，每3位进行分隔。
    .2f：小数点后保留2位。
"""
str5 = "{:*^20,.2f}".format(float2)
print("str5:",str5) # ********3.14********
# （4）使用大括号{}来转义大括号
print ("{0} 对应的位置是 {0}".format("hello"))
print ("{} 对应的位置是 {{0}}".format("hello"))
# （5）f-字符串
# 字符串前加上一个 f ，字符串中的{}内写入变量名
str6 = f"int2 = {int2}, float2 = {float2}"
print(str6) # int2 = 10, float2 = 3.14159
# {}内变量名后可以加上 = ，打印时会在变量值前加上 变量名=。
str7 = f"{int2 = }, {float2 = }"
print(str7) # int2 = 10, float2 = 3.14159
# {}外再套一层{}，即{{}}，会转义。
str8 = f"{{int2 = }},{{float2 = }}"
print(str8) # {int2 = },{float2 = }