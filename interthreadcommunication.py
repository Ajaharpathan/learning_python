
#4. FIFO, LIFO priority

from threading import * 
from queue import *

q=PriorityQueue()
q.put(1, "python")
q.put(3, "java")
q.put(4, "da")
q.put(2, "sap")

while not q.empty():
    print(q.get())


# q=PriorityQueue()
# q.put(12)
# q.put(4)
# q.put(56)
# q.put(23)

# while not q.empty():
#     print(q.get())



#a LIFO
# from random import *
# from threading import *
# import time
# import random 
# import queue

# q=LifoQueue()
# q.put(10)
# q.put(5)
# q.put(13)
# q.put(30)
# q.put(70)


# while not q.empty():
#     print(q.get())




#3. using Queue Object
# from random import *
# from threading import *
# import time
# import random 
# import queue




# q= queue.Queue()
# q.put(10)
# q.put(5)
# q.put(13)
# q.put(30)
# q.put(70)


# while not q.empty():
#     print(q.get())


# q = queue()

# def producer():
#     while True:
#         item = randint(1, 100)
#         print("producer producing item:", item)
#         q.put(item)
#         print("producer giving notification")
#         time.sleep(5)

# def consumer():
#     while True:
#         print("consumer waiting for updating:")
#         print("consumer consuming items:", q.get())
#         time.sleep(5)

# t1=Thread(target=producer)
# t2=Thread(target=consumer)
# t1.start()
# t2.start()                




#2. using condition ojbect
# from threading import *
# import time

# c = Condition()
# def consumer():
#     c.acquire()
#     print("consumer waiting")
#     time.sleep(3)
#     c.wait(5)
#     print("Consumer got notification & consuming items")
#     c.release()


# def producer():
#     c.acquire()
#     print("producer producing")
#     time.sleep(3)
#     print("producer giving notification")
#     time.sleep(20)
#     c.notify()
#     c.release()
        
# t1=Thread(target=consumer)
# t2=Thread(target=producer)
# t1.start()
# t2.start()


# e = Event()

# def consumer():
#     print("Consumer thread waiting for updation")
#     e.wait()
#     time.sleep(5)
#     print("Consumer got notification and consuming items..")


# def producer():
#     time.sleep(5)
#     print("producer thread producing items...")
#     time.sleep(5)
#     print("Producer thread giving notification by setting event")
#     e.set()

# t1 = Thread(target=producer)
# t2 = Thread(target=consumer)
# t1.start()
# t2.start()    