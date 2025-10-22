from random import randint

balance = randint(0,100)
print(f"余额：{balance}")
price = 50

if balance < price:
    print("余额不足，请充值")
else:
    balance -= price
    print(f"消费成功，余额：{balance}")
print("欢迎下次光临")