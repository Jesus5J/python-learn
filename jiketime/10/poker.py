import random
from collections import namedtuple

allcards = namedtuple('allcards',['ranks','color'])

class Poker(object):
    numberRanks = [str(card) for card in range(2,11)]
    charRanks = list('JQKA')
    allRanks = numberRanks + charRanks
    colors = 'heart spade diamond club'.split()
    jokes = 'red black'.split()

    def __init__(self):
        self.cards =[allcards(r,s) for r in self.allRanks for s in self.colors] + [allcards('joke',s) for s in self.jokes]

    def __len__(self):
        return len(self.cards)

    def __getitem__(self,p):
        return self.cards[p]

    def __add__(self,other):
        return self.cards +list(other)

mycard = Poker()

# print(f"扑克牌的总数量是{len(mycard)} 张")
#
# print(list(i for i in mycard))
#
# print(f"第五张牌是{mycard[4]}")
#
# print(f"随机抽取一张为{random.choice(mycard)}")

mycard2 = Poker()

# 两副牌混合
newcard = mycard+mycard2

random.shuffle(newcard)
print(f"洗牌后抽取一张{newcard.pop()}")

print(f"现在桌面伤扑克的数量是{len(newcard)}")

