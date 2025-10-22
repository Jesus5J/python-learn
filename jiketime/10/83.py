from multiprocessing import Queue

# q = Queue(3) # 队列最多放3个数据
#
# # 当放入超过队列上限时，进程会阻塞
# q.put("11")
# q.put("22")
# # q.put("33")
# # q.put("44")
# # print(q.full()) # 检测队列当前是否已满，是则返回True
# # print(q.empty()) # 检测队列当前是否为空，是则返回True
# print(q.qsize())

#
# from multiprocessing import Pipe
#
# a,b = Pipe()
#
# # a发送给b
# # a.send([1,'hello',None]) # [1, 'hello', None]
# # print(b.recv())
#
# # b发送给a
# b.send_bytes(b'thank you')
# print(a.recv_bytes()) # b'thank you

from multiprocessing import shared_memory

shm_a = shared_memory.SharedMemory(create=True,size=10)
type(shm_a.buf) # <class 'memoryview'>
buffer = shm_a.buf
len(buffer) # 10

buffer[:4] = bytearray([22,33,44,55]) # 一次修改多个字节
buffer[4] = 100 # 一次修改单个字节
# 关联到现有的共享内存块
shm_b = shared_memory.SharedMemory(shm_a.name)
# print(buffer)
# buffer[4]