from random import randint

# 定义年龄并打印
print("此人年龄为", age := randint(0, 100))
if age < 2:
  # 如果年龄<2
  print("这是个婴儿")
elif age < 4:
  # 如果2<=年龄<4
  print("这是个幼儿")
elif age < 13:
  # 如果4<=年龄<13
  print("这是个儿童")
elif age < 20:
  # 如果13<=年龄<20
  print("这是个青少年")
elif age < 65:
  # 如果20<=年龄<65
  print("这是个成年人")
else:
  # 如果65<=年龄
  print("这是个老人")