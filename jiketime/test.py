# 四则运算计算器
# num1 = input("请输入一个数字")
# num2 = input("请输入另一个数字")
# op = input("请输入运算符号")
# result = eval(f"{num1}{op}{num2}")
# print(f"结果是: {result}")

#浮点运算器
# def parse_number(s):
#     return float(s) if '.' in s else int(s)
# num1 = parse_number(input("请输入一个数字:"))
# num2 = parse_number(input("请输入另一个数字:"))
# op = input("请输入运算符号:")
# result = eval(f"{num1}{op}{num2}")
# print(f"结果是: {result}")

# var1 = 'hello world! this is a long string'
# var2 = 'hello world! this is a long string'
#
# id(var1)
# id(var2)
#
# print(var1 is var2)

# [ [ 1, 2, 3 ],[ 4, 5, 6 ],[ 7, 8, 9 ] ]

# list1 = []
# #1,2,3,4,5,6,7,8
# for i in range(1,8,3):
#     sublist = [i,i+1,i+2]
#     list1.append(sublist)
# print(list1)

    
# print(list('red'))

# print([x for x in range(1,10)])

# list1 = ['a','b','c','d']
# print(list1[0]) # a
# print(list1[1]) # b
# print(list1[-1]) # d
#
# list2 = ['a','b',['c','d']]
# print(list2[2] [0])

import pprint


# with open("24-demo.txt") as f:
#     file_data = f.readlines()
#     # pprint.pprint(file_data)
#     print(len(file_data))

# list1 = ['r','g','b','g','b','r']
# set1 = set(list1)
# set1.add
# print(set1)
#
# set1 = {'a','b','c'}
# set2 = {'a'}
# print(set2 <= set1)

# dict1 = {'one':'1','two':'2','four':'4'}
# new_dict1 = {'one':'1','two':'3','three':'3'}
#
# dict1 |= new_dict1
# print(dict1)
# print(new_dict1)
# print(dict1['one'])
# print(dict1.get('one'))
# print(dict1.items())
# del dict1['one']
# print(dict1)
# for key,value in dict1.items():
#     print(key,value)
# dict1['three'] = '3'
# print(dict1.pop('one'))
# print(dict1.setdefault('three', '30'))

# print(dir(frozenset))


# import random
# num = int(random.random()*100)
# if num % 3 == 0:
#     print(f"随机数：{num}可以被3整除")
# else:
#     print(f"随机数：{num}不可以被3整除")

# num = int(input("请输入一个数字:\n"))
# if num < 0:
#     num = 0
#     print("负数置为0")
# elif num == 0:
#     print("num是零")
# elif num == 1:
#     print("num是壹")
# else:
#     print(f"num的值是{num}")

# http_response_status = 500
# match http_response_status:
#     case 400:
#         print("Bad request")
#     case 404:
#         print("Not found")
#     case 418:
#         print("I'm a teapot")
#     case _:
#         print("Something's wrong with the internet")

# match http_response_status:
#     case 400 | 404 | 418:
#         print("Bad request")
#     case _:
#         print("Something's wrong with the internet")

# month = int(input("请输入月份\n"))
# match month:
#     case 1 | 2 | 3:
#         print("spring")
#     case 4 | 5 | 6:
#         print("summer")
#     case 7| 8 | 9:
#         print("autumn")
#     case 10 | 11 | 12:
#         print("winter")
#     case _:
#         print("error")

# numbers = 1
# while numbers <= 3:
#     list1[1]
#     print(f"numbers = {numbers}")
#     numbers += 1
# print(numbers)

# numbers = 10
# while numbers > 1:
#     numbers -= 1
#     if numbers == 5:
#         # break
#         continue
#     print(f"numbers: {numbers}")

# numbers = 0
# list1 = []
# while numbers < 5:
#     list1.append(numbers)
#     numbers += 1
#
# print(f"list1: {list1}")

# list1 = [0, 1, 2, 3, 4]
# list1.pop(0)
# print(list1)
# i = 0
# while i < len(list1):
#     print(list1[i])
#     i += 1
# import random
# target_number = int(random.random()*100)
#
# times = 0
# while times < 3:
#     print(target_number)
#     user_guess = int(input("请输入你猜测的数字："))
#     times += 1
#     if user_guess == target_number:
#         print("恭喜你猜对了")
#         break
#     else:
#         print("抱歉，没猜对，再试试")
#         continue
# print(f"三次没有猜对,正确答案是{target_number}")

# def func(num,*args,num1):
#     print(num)
#     print(args)
#     print(num1)
# func(2,1,1,1,num1 = 300)
#
# def func(num,**args): # **表示字典
#     print(num)
#     print(args)
#
# func(100,a = 1,b = 2,c= 3,d = 4,e = 5)











