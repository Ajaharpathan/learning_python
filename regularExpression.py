import re
import urllib, urllib.request

s="https://support.rediff.com/"
u=urllib.request.urlopen(s)
data=str(u.read())
m=re.findall("[a-z]*@rediff.co.in", data)
print(m)




# s="https://www.google.com"
# u=urllib.request.urlopen(s)
# data=str(u.read())
# # print(data)
# title=re.findall("<title>(.*)</title>", data)
# print(title)

# f1=open('abc.txt','r')
# f2=open('abc1.txt', 'w')
# for every_line in f1:
#     numbers = re.findall("[7-9]\d{9}", every_line)

#     for num in numbers:
#         f2.write(num + "\n")

# f1.close()
# f2.close()

# s1=input("Enter mobile number:")
# m=re.fullmatch('[7-9]\d{9}',s1)

# if m != None:
#    print("Valid mobile number")
# else:
#     print("not valid mobile number:")

# print(m)



#9. split()
# s="www.azharpathan"
# s1=re.split("\.", s)
# print(s1)

# s="python%is@easy"
# s1=re.split("\W", s)
# print(s1)


#8. sub(), subn()
# s1=input("Enter your manin strings:")
# s2=input("enter old pattern: ")
# s3=input("Enter new pattern: ")
# s=re.sub(s3,s2,s1)
# # s=re.subn(s2, s3, s1)
# print(s)

#7. findall()
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# l=re.findall(pattern,s1, re.IGNORECASE)

# print(l)


#6. Search()------^(startwith), $(endwith)
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.search(pattern,s1, re.IGNORECASE)
# if match != None:
#     print("Match index: ",match.start())
#     print(match.group()) 
# else:
#     print("No match found:")



#5. Fullmatch()
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.fullmatch(pattern,s1)
# if match != None:
#     print("Match index: ",match.start())
#     print(match.group())
# else:
#     print("No match found:")

#4.  match()
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.match(pattern,s1)
# if match != None:
#     print("Match index: ",match.start())
#     print(match.group())
# else:
#     print("No match found:")



#3. Quantifier a, a+, a*, a? a{m}, a{n, m}
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.finditer(pattern,s1)
# for i in match: 
#     # print("start index: ", i.start())
#     print("Matched word: ", i.group(),"------", i.start() )
#     # print("End index: ", i.end())
#     print("---------------") 


#2. Predefined ----\s, \S, \d, \D, \w, \W.
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.finditer(pattern,s1)
# for i in match:
#     # print("start index: ", i.start())
#     print("Matched word: ", i.group())
#     # print("End index: ", i.end())
#     print("---------------") 


#1. character classes [abc], [^abc], [a-z][A-Z][0-9][A-ZA-Z0-9][^A-ZA-Z0-9]
# s1=input("Enter main string")
# pattern=input("Enter pattern to search")
# match=re.finditer(pattern,s1)
# for i in match:
#     # print("start index: ", i.start())
#     print("Matched word: ", i.group())
#     # print("End index: ", i.end())
#     print("---------------") 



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


# p=input("enter a pattern")
# s1=input("Enter main string")
# pattern=re.compile(s1)
# match=pattern.finditer(s1)
# counter = 0
# for i in match:
#     print("start index:", i.start())
#     print("matched word:", i.group())
#     print("end index:", i.end())
#     counter+=1
#     print("_______")

# print("no of occurence:", counter)    