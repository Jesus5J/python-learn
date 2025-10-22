rabbit = 2
week = 1
while week < 10:
    rabbit = rabbit + rabbit * 2
    week += 1
    # if week == 5:
    #     break
else:
    print(f"第{week}周有{rabbit}只兔子")
print("执行完毕")

# 打印进度条
# import time
#
# num = 1
# while num <= 100:
#         print("\r" + "=" * num,end="")
#         num += 1
#         time.sleep(0.05)

# import time
#
# total = 20
# for i in range(total + 1):
#         print("\r[" + "=" * i + " " * (total - i) + f"] {i / total * 100:.0f}%", end="")
#         print("\r[" + "=" * i  + f"] {i / total * 100:.0f}%", end="")
#         time.sleep(0.1)