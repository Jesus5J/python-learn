# 使用python数据库
from tinydb import TinyDB
db = TinyDB('./db.json')

with open("./24-demo.csv",encoding='utf-8') as f:
    file_data = f.readlines()
    # print(file_data)

friend_1 = {'name':file_data[0].split(',')[0], 'source':file_data[0].split(',')[1], 'tel':file_data[0].split(',')[2].strip()}
friend_2 = {'name':file_data[1].split(',')[0], 'source':file_data[1].split(',')[1], 'tel':file_data[1].split(',')[2].strip()}
friend_3 = {'name':file_data[2].split(',')[0], 'source':file_data[2].split(',')[1], 'tel':file_data[2].split(',')[2].strip()}

"""
问题：
1 假如文件中有更多的行怎样简便处理？
2 怎样知道已经处理完所有的行了？
3 如果文件格式不规范怎么办？
4 这么写很啰嗦，有没有更优雅的写法？
"""

# 将通讯录中的好友信息写入数据库
# db.insert_multiple([
#     friend_1,
#     friend_2,
#     friend_3
# ])
# 查看所有元素
# print(db.all())

# 根据姓名查电话
from tinydb import Query
friend = Query()
friend_info = db.search(friend.name == '张三')
print(friend_info)

print(f"{friend_info[0]['name']}的电话是{friend_info[0]['tel']}")
