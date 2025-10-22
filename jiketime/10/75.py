# from collections import namedtuple
# # 采用命名元组定义一个数据类型作为2维坐标
# Point = namedtuple('Point', ['x', 'y'])
# # 可以采用顺序也可以关键字赋值
# p1 = Point(11,y=22)
# p2 = Point(11,y=22)
# # 获取值.方式也可以采用索引
# print(p1.x is p1[0]) #True
#
# print(p1+p2) # (11, 22, 11, 22)
# # 实现p1+ p2 = (x1+x2,y1+y2)
# # 继承nametuple，重写+所对应的__add__方法
# class Point_2D(namedtuple('Point_2D', ['x', 'y'])):
#     def __add__(self, other):
#         self.other_x,self.other_y = other
#         return self.x+self.other_x,self.y+self.other_y
#     def __sub__(self, other):
#         self.other_x,self.other_y = other
#         return self.x - self.other_x, self.y - self.other_y
# p1 = Point_2D(1,2)
# p2 = Point_2D(3,4)
# print(p1 + p2) # (4, 6)
# print(p1 - p2) # (-2, -2)


# from collections import deque
# # 新建一个包含三项的双端队列
# d = deque('ghi')
# # 迭代双端队列的元素
# # for elem in d:
# #     print(elem.upper())
#
# # 添加一个新条目到右端
# d.append('j')
# # 添加一个新条目到左端
# d.appendleft('k')
# # 返回并移除最右端的项
# d.pop()
# # 返回并移除最左端的项
# d.popleft()
# # 列出双端队列的内容
# list(d) # ['g', 'h', 'i']
# # 一次添加多个元素
# d.extend('jkl') # ['g', 'h', 'i', 'j', 'k', 'l']
# print(d)
# from collections import Counter
# # 统计一个列表中各单词的出现次数
# cnt = Counter()
# for word in ['red', 'blue', 'red', 'green', 'blue', 'blue']:
#     cnt[word] += 1
# print(cnt)
#
# # 计数器初始化
# c1 = Counter('gallahad') # 可迭代对象
# c2 = Counter({'red': 4, 'blue': 2}) # 映射
# c3 = Counter(cats=4, dogs=8) # 关键字
#
# #kv对查询计数器
# c2['red'] # 4
# c2['yellow'] # 0
# c3['cats'] # 4
from collections import UserDict

class MyDict(UserDict):
    # 重写赋值的魔术方法，增加判断key存在的逻辑
    def __setitem__(self, key, value):
        if key in self.data.keys():
            print(f"字典里已经有key{key},不能再覆盖")
        else:
            self.data[key] = value
dict1 = MyDict()
dict1['a'] = 1
dict1['a'] = 2