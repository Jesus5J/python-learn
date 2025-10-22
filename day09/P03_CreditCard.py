"""
    该案例演示了使用封装信用卡类设计案例
"""
class CreditCard:
    def __init__(self,name):
        self.name = name
        self.__password = None
        self.__balance = None

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self,password):
        if password == "88888888":
            print("密码正确")
        else:
            print("密码错误")
        self.__password = password

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self,balance):
        if balance < 0:
            print("信用卡爆了")
        else:
            print(f"消费成功，余额还剩{balance}元")
        self.__balance = balance

card_1 = CreditCard("张三")
print(card_1.password) # 实例无法直接获取密码
card_1.password = "1023" # 密码错误
card_1.password = "88888888"
card_1.balance = 200
card_1.balance = -100