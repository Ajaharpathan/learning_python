
import pickle

class Employee:
    def __init__(self,name, age, sal):
        self.name=name
        self.age=age
        self.sal=sal

    def display(self):
        print("Name", self.name)
        print("Age:", self.age)
        print("Salary:", self.sal)

n=int(input("Enter how many record you print"))

f=open("Emp.txt", "wb")

for i in range(n):
    print("Enter employee Details", i+1)

name=input("Enter Your Name:")
age=int(input("Enter your age:"))
sal=float(input("Enter your salary:"))

e1=Employee(name, age, sal)
pickle.dump(e1, f)


import pickle

f=open("Emp.txt", "rb")
e=pickle.load(f)
while True:
    try:
        e1 = pickle.load(f)
        e1.display()

    except:
        EOFError
        break
        print("All Employees Completed") 

f.close()          



#2. reading object from a file(unpickling)

# import pickle

# class Employee:
#     def __init__(self,name, age, sal):
#         self.name=name
#         self.age=age
#         self.sal=sal

#     def display(self):
#         print("Name", self.name)
#         print("Age:", self.age)
#         print("Salary:", self.sal)

# f=open("emp.txt", "rb")
# e=pickle.load(f)
# print(e)
# e.display()





#1. Writing object to a file
# import pickle

# class Employee:
#     def __init__(self,name, age, sal):
#         self.name=name
#         self.age=age
#         self.sal=sal

#     def display(self):
#         print("Name", self.name)
#         print("Age:", self.age)
#         print("Salary:", self.sal)

# e1=Employee("Ajahar", 23, 56000)
# # e1.display()
# f=open("Emp.txt", "wb")
# pickle.dump(e1,f)
# f.close()           