from threading import *
import time
#6.join
def f1():
   for i in range(5):
     time.sleep(5) 
     print("Child1 thread name:",current_thread().name)

th1 = Thread(target=f1)
th1.start()
#th1.join()
th1.join(12)
for i in range(5):
    time.sleep(5) 
    print("thread name:", current_thread().name)
    


#5.is_alive
# def f1():
#     time.sleep(5)
#     print("Child1 thread name:",current_thread().name)
#
# th1=Thread(target=f1,name="Child1")
# th2=Thread(target=f1,name="Child2")
# th1.start()
# th2.start()
# print("Is Child1 alive?",th1.is_alive())
# print("Is Child2 alive?",th2.is_alive())
# time.sleep(12)
# print("Is Child1 alive?",th1.is_alive())
# print("Is Child2 alive?",th2.is_alive())


#4.enumerate

# def f1():
#     time.sleep(5)
#     print("Child1 thread name:",current_thread().name)
#
# th1=Thread(target=f1,name="Child1")
# th2=Thread(target=f1,name="Child2")
# th3=Thread(target=f1,name="Child3")
# th1.start()
# th2.start()
# th3.start()
# #print(enumerate())
# for i in enumerate():
#     time.sleep(1)
#     print(i)


#3.active _count
# def f1():
#     time.sleep(5)
#     print("Child1 thread name:",current_thread().name)
#
# def f2():
#     time.sleep(5)
#     print("Child2 thread name:",current_thread().name)
#
#
# print("count of active thread:",active_count())
# th1=Thread(target=f1,name="Python")
# th2=Thread(target=f2,name="Java")
# th1.start()
# th2.start()
# print("count of active thread:",active_count())
# time.sleep(18)
# print("count of active thread:",active_count())
#

# #2.ident
# print("Current_thread name:",current_thread().name)
# print("Main thread ident:",current_thread().ident)
#
# def f1():
#     time.sleep(2)
#     print("Child1 thread name:",current_thread().name)
#
# def f2():
#     time.sleep(2)
#     print("Child2 thread name:",current_thread().name)
#
# th1=Thread(target=f1,name="Python")
# th2=Thread(target=f2,name="Java")
#
# th1.start()
# th2.start()
# print("Thread1 ident:",th1.ident)
# print("Thread2 ident:",th2.ident)
# print("end of application")



#1.changing name
# print("Current_thread name:",current_thread().name)
# current_thread().name="Fortune"
# print("Main Thread name:",current_thread().name)
#
# def f1():
#     time.sleep(2)
#     print("Child1 thread name:",current_thread().name)
#
# def f2():
#     time.sleep(2)
#     print("Child2 thread name:",current_thread().name)
#
# th1=Thread(target=f1,name="Python")
# th2=Thread(target=f2,name="Java")
# th1.start()
# th2.start()
# print("end of application")
#
#

#----------------------------------------------------------------------
# print("Current_thread name:",current_thread().name)
# current_thread().name="Fortune"
# print("Main Thread name:",current_thread().name)
#
# def f1():
#     current_thread().name="Python"
#     time.sleep(2)
#     print("Child1 thread name:",current_thread().name)
#
# def f2():
#     current_thread().name = "Java"
#     time.sleep(2)
#     print("Child2 thread name:",current_thread().name)
#
# th1=Thread(target=f1)
# th2=Thread(target=f2)
# th1.start()
# th2.start()
# print("end of application")