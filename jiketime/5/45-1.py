files_name = ["demo1.txt","demo2.txt","demo3.txt"]
files_data = []

for f_name in files_name:
    with open(f_name) as f:
        files_data.append(f.read())

print(files_data)
# with open("demo4.txt","w") as f:
#     for data in files_data:
#         f.write(data)
