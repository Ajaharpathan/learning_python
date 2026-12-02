from threading import *
import time

print(current_thread().name)


#B. Executing multiple thread
#b. with extending class
class Mythred(Thread):
    def run(self):
        for i in range(5):
            time.sleep(1)
            print("Child thread")

th1=Mythred()
th2=Mythred()
th3=Mythred()
th1.start()
th2.start()
th3.start()
print("End of application")

#a. Without class
#... Thread with difference functions

# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("Child thread1")

# def f2():
#     for i in range(5):
#         time.sleep(1)
#         print("Child thread2")

# th1=Thread(target=f1)
# th2=Thread(target=f1)
# th1.start()
# th2.start()
# for i in range(5):
 


# One function multiple thread
# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("child thread")

# th1=Thread(target=f1)
# th2=Thread(target=f1)
# th3=Thread(target=f1)
# th1.start()
# th2.start()
# th3.start()

# print("End of application")   




#A. Creating threads
#4. without extending class
# class Mythread():
#     def show(self):
#         for i in range(5):
#             time.sleep(1)
#             print("Child thread")

# my=Mythread()
# th1=Thread(target=my.show)
# th1.start()


# for i in range(5):
#     time.sleep(1)
#     print("main thread")

# print("end of application")

#3. without overriding run method
# class Mythread(Thread):
#     def show(self):
#         for i in range(5):
#             time.sleep(1)
#             print("Child thread")

# my=Mythread()
# th1=Thread(target=my.show)
# th1.start()


# for i in range(5):
#     time.sleep(1)
#     print("main thread")

# print("end of application")     




#2. creating thread with extending thread class
# class Mythread(Thread):
#     def run(self):
#         for i in range(5):
#             time.sleep(1)
#             print("Child thread")

# th1=Mythread()
# th1.start()


# for i in range(5):
#     time.sleep(1)
#     print("main thread")

# print("end of application")    

#1. creating thread without class
# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("child thread")

# th1=Thread(target=f1)
# th1.start()

# for i in range(5):
#     time.sleep(1)
#     print("Main thread")

# print("End of application") 