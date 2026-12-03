from threading import *
import time
 
#3.using semaphore
l=Semaphore(4)

def display(name):
  l.acquire()
  for i in range(3):
    print("Good evening:",end="")
    time.sleep(1)
    print(name)
  l.release()

th1=Thread(target=display,args=("Tom",))
th2=Thread(target=display,args=("Jack",))
th3=Thread(target=display,args=("Jill",))
th4=Thread(target=display,args=("Azar",))
th5=Thread(target=display,args=("Deepak",))
th6=Thread(target=display,args=("Sahil",))
th7=Thread(target=display,args=("Aditya",))
th8=Thread(target=display,args=("Devidas",))
th1.start()
th2.start()
th3.start()
th4.start()
th5.start()
th6.start()
th7.start()
th8.start()








#2. using RLock

# l=RLock()
# def factorial(x):
#     l.acquire()
#     if x==1 or x==0:
#         f=1
#     else:
#         f=x*factorial(x-1)
#     l.release()
#     return f

# def result(n):
#     print("The factorial of n", n, "is", factorial(n))

# th1=Thread(target=result, args=(4,))
# th2=Thread(target=result, args=(6,))
# th1.start()  
# th2.start()



#using Lock
# l=Lock()

# def display(name):
#     l.acquire()
#     for i in range(3):
#         print("good evening:")
#         time.sleep(2)
#         print(name)
#     l.release()

# th1=Thread(target=display, args=("Ajahar",))
# th2=Thread(target=display,args=("Pathan",))
# th1.start()
# th2.start()        