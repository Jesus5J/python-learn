"""
    定义一个类，表示汉堡
"""

class Hamburger():
    def __init__(self):
        self.element = {"vegetable":0,"meat":0}
        pass

    def addVegetable(self):
        self.element["vegetable"] += 1

    def removeVegetable(self):
        if self.element["vegetable"] > 0:
            self.element["vegetable"] -= 1
        else:
            self.element["vegetable"] = 0


    def addMeat(self):
        self.element["meat"] += 1

    def removeMeat(self):
        if self.element["meat"] > 0:
            self.element["meat"] -= 1
        else:
            self.element["meat"] = 0
    def showHamburger(self):
        vegetable = self.element["vegetable"]
        meat = self.element["meat"]
        return f"vegetable: {vegetable}, meat: {meat}"

    def showlayers(self):
        return f"一共有{self.element["vegetable"] + self.element["meat"]}层"

Hamburger = Hamburger()
Hamburger.addVegetable()
Hamburger.addMeat()

print(Hamburger.showHamburger())
print(Hamburger.showlayers())