#2. with multi threading

import time
from threading import *
def doubles(numbers):
    for i in numbers:
        time.sleep(1)
        print("double is: ", 2*i)

def squares(numbers):
    for n in numbers:
        time.sleep(1)
        print("square is: ", n*n)

numbers=[2,3,4,5,6,7]
th1=Thread(target=doubles,args=(numbers,))
th2=Thread(target=squares,args=(numbers,))
begintime=time.time()
th1.start()
th2.start()
th1.join()
th2.join()
endtime=time.time()
print("total time taken: ", endtime-begintime)


#1. Without Multi threading:

# import time
# def doubles(numbers):
#     for i in numbers:
#         time.sleep(1)
#         print("Double is:",  2*1)

# def squares(numbers):
#     for n in numbers:
#         time.sleep(1)
#         print("square is:", n*n)

# numbers=[2, 3, 4, 5, 6, 7]
# begintime=time.time()
# doubles(numbers)
# squares(numbers)
# endtime=time.time()
# print("total time taken:", endtime-begintime)                