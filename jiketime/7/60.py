#
class WaterMixin(object):
    def __init__(self):
        self.temperature = None
        self.volume = 0

    def addWater(self,temp,num):
        self.volume = num
        if temp == "hot":
            self.temperature = "hot"
        elif temp == "cold":
            self.temperature = "cold"

        return f"add {self.temperature} water {self.volume} ml"

class CoffeeMixin(object):
    def __init__(self):
        self.num = 0
    def addCoffee(self, num):
        self.num = num
        return f"add coffee {self.num} part"

class MilkMixin(object):
    def __init__(self):
        self.temperature = None
        self.volume = 0

    def addMilk(self,temp,num):
        self.volume = num
        if temp == "hot":
            self.temperature = "hot"
        elif temp == "cold":
            self.temperature = "cold"

        return f"add {self.temperature} milk {self.volume} ml"



# 创建咖啡类,采用混入的方式继承
class Coffee(WaterMixin,MilkMixin,CoffeeMixin):
    # 初始化
    def __init__(self,water = -1,water_temp = "cold",milk = -1,milk_temp="cold",coffee = -1):
        self.water = water
        self.water_temp = water_temp
        self.milk = milk
        self.milk_temp = milk_temp
        self.coffee = coffee
        # 参数合并
        self.prescription = []

        if int(self.water) > 0:
            self.prescription.append(WaterMixin().addWater(self.water_temp,self.water))

        if int(self.coffee) > 0:
            self.prescription.append(CoffeeMixin().addCoffee(self.coffee))

        if int(self.milk) > 0:
            self.prescription.append(MilkMixin().addMilk(self.milk_temp,self.milk))
    def showPrescription(self):
        for i in self.prescription:
            print(i)



a = Coffee(water = 150,water_temp = "cold",coffee = 1)
a.showPrescription()