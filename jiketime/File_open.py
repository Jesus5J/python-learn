"""
    演示文件的打开
"""

file_handle = open("24-demo.txt")

print(file_handle.readlines())

with open("24-demo.txt") as f:
    file_data = f.readlines()
    # pprint.pprint(file_data)
    print(len(file_data))