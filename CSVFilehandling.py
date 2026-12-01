import csv

#4. reading with reader
f=open("Employees.csv", "r")
reader=csv.reader(f)
print(reader)
data=list(reader)
for row in data:
    for x in row:
        print(x, " ", end="")
    print()
# print(data)
# for row in data:
#     for x in row:
#         print(x)
    
f.close()




#3. Reading with dictreader object
# f=open("Countries.csv", "r")
# r=csv.DictReader(f)
# for row in r:
#     print(row["Country"], "----------------", row["Capital"])
# f.close()



#2. Using dictwriter object

# f=open("Countries.csv", "w", newline="")
# myfeild=["Country", "Capital"]
# w=csv.DictWriter(f, fieldnames=myfeild)
# w.writeheader()
# w.writerow({'Country':'US', 'Capital':"Washington"})
# w.writerow({"Country":"India", 'Capital':'New Delhi'})
# f.close()


#1. Using writer object

# f=open("Employees.csv", "w", newline="")
# w=csv.writer(f)
# w.writerow(["Empid", "Empname", "Salary"])
# w.writerow([101,"tom", 30000])
# w.writerow([102, "Ajhar", 35000])
# f.close()


# w.writerow(["Empid", "Empname", "Salary"])

# n = int(input("How many employees? "))

# for i in range(n):
#     empid = int(input("Enter Employee ID: "))
#     empname = input("Enter Employee Name: ")
#     salary = float(input("Enter Employee Salary: "))

#     w.writerow([empid, empname, salary])

# f.close()

