"""
    字典演示
# 创建字典对象
dict1 = {} # 空字典
dict2 = dict() # 空字典
dict3 = {"name":"Jack","age":18,"gender":"male"}
dict4 = dict(name="Bob",age=19,gender="male")
dict5 = dict([("a","A"),("b","B"),("c","C")])

print(dict1,type(dict1))
print(dict2,type(dict2))
print(dict3,type(dict3))
print(dict4,type(dict4))
print(dict5,type(dict5)) # {'a': 'A', 'b': 'B', 'c': 'C'} <class 'dict'>

# 向字典中添加元素以及对元素进行修改
dict1 = {"name": "Alice", "age": 18, "gender": "male"}
dict1["age"] = 20
dict1["add"] = "beijing"
print(dict1)

# 向字典中添加元素以及对元素进行修改
dict1 = {"name": "Alice", "age": 18, "gender": "male"}
dict1["age"] = 20
dict1["add"] = "beijing"
print(dict1)

# 判断字典中是否包含key
dict1 = {"name": "Alice", "age": 18, "gender": "male"}
print("name" in dict1)
# 不能对value进行判断
print("Alice" in dict1)
# 获取字典长度
print(len(dict1))

dict1 = {"swk":"六小龄童","bj":"马德华","shs":"闫怀礼","ts":"迟重瑞"}

# 遍历出字典的所有key
keys = dict1.keys()
print(keys)
for key in keys:
    print(key)

# 遍历出字典的所有value
values = dict1.values()
print(values,type(values)) # <class 'dict_values'>
for val in values:
    print(val,type(val))

# 对k-v同时进行遍历--方式1
keys = dict1.keys()
for key in keys:
    print(f"{key}------{dict1.get(key)}")

# 对k-v同时进行遍历--方式2
items = dict1.items()
print(items) # dict_items([('swk', '六小龄童'), ('bj', '马德华'), ('shs', '闫怀礼'), ('ts', '迟重瑞')])
print(type(items)) # <class 'dict_items'>
for item in items:
    print(item)

# 删除字典元素
del dict1["swk"]
dict1.clear() # 清空字典
del dict1 # 删除字典
print(dict1)

# dict.pop(key[,default])	获取key所对应的value，同时删除该键值对，可设置默认值
print(dict1.pop("swk")) # 六小龄童
print(dict1)

# dict.popitem()	取出字典中的最后插入的键值对，字典为空则报错
print(dict1.popitem()) # ('ts', '迟重瑞')

# dict1.update(dict2)	将dict2中的键值对更新到dict1中
dict2 = {"nz":"哪吒"}
dict1.update(dict2)
print(dict1)
"""
dict1 = {"swk":"六小龄童","bj":"马德华","shs":"闫怀礼","ts":"迟重瑞"}


# dict.setdefault(key[,default])	获取字典中key对应value，可设置默认值。若key不存在于字典中，将会添加key并将value设为默认值
dict1.setdefault("zz","吴承恩")
print(dict1) # {'swk': '六小龄童', 'bj': '马德华', 'shs': '闫怀礼', 'ts': '迟重瑞', 'zz': '吴承恩'}

# dict.fromkeys(seq[,default])	以序列seq中元素做字典的key创建一个新字典，可设置value的默认值
dict2 = dict1.fromkeys(range(5))
print(dict2) # {0: None, 1: None, 2: None, 3: None, 4: None}