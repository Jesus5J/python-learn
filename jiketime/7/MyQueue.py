"""
    需求分析：一个排队的例子
    按照需求，不管是哪种队列，都得有入队和出队的方法
    还得考虑队列满和队列空两种情况

"""

class MyQueue:
    '''定义一个队列'''

    def __init__(self, maxsize):
        '''初始化队列长度'''
        self.maxsize = maxsize
        self.queue = []

    def full(self):
        '''队列最大长度'''
        return 0 < self.maxsize <= len(self.queue)

    def empty(self):
        '''队列长度为 0'''
        return not len(self.queue)

    def put(self, item):
        '''放入数据'''
        if not self.full():
            self.queue.insert(0, item)

    def get(self):
        '''取出数据'''
        if not self.empty():
            self.queue.pop()

myq = MyQueue(3)
myq.put(123)
myq.put(456)
myq.put(789)
for item in myq.queue:
    print(item)

print(myq.full())

myq.get()
myq.get()
myq.get()
print(myq.empty())