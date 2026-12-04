import re

#2. finditer () of re module
# p=input("Enter a pattern")
# s1=input("Enter main string:")
# match=re.finditer(p,s1)
# for i in match:
#     print("Start index:", i.start())
#     print("Matched word:", i.group())
#     print("End index:", i.end())
#     print("_______")


#1. Compile / finditer

# pattern=re.compile("python")
# s1="python is easy, python is cool"
# match=pattern.finditer(s1)
# for i in match:
#     print("Start index:", i.start())
#     print("Matched out:", i.group())
#     print("End index:", i.end())


p=input("enter a pattern")
s1=input("Enter main string")
pattern=re.compile(s1)
match=pattern.finditer(s1)
counter = 0
for i in match:
    print("start index:", i.start())
    print("matched word:", i.group())
    print("end index:", i.end())
    counter+=1
    print("_______")

print("no of occurence:", counter)    