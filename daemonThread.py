
from threading import *
import time

def coaching():
    for i in range(1,12):
        time.sleep(2)
        print("classs:",i)

th1=Thread(target=coaching)
th1.daemon=True
th1.start()

time.sleep(8)
print("Exam finished")







# from threading import *
# import time
# print("Is current thread daemon:",current_thread().daemon)
# def f1():
#     time.sleep(1)
#     print("child thread")
#
# th1=Thread(target=f1)
# print("Is child thread daemon:",th1.daemon)
# th1.daemon=True
# print("Is child thread daemon:",th1.daemon)
# th1.start()

