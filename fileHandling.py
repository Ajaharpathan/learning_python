#9.zipping and unzipping
# from zipfile import *

#b.unzipping files
# f=ZipFile("Myzipfiles.zip","r",ZIP_STORED)

# l=f.namelist()
# print(l[0])
# fname=l[0]
# f1=open(fname,"r")
# data=f1.read()
# print(data)
# f1.close()
# f.close()

# print(f.namelist())
# for file in f.namelist():
#     print(file)
# f.close()


# # a.creating zipfile
# f=ZipFile("Myzipfiles.zip","w",ZIP_DEFLATED)
# f.write("Test1.txt")
# f.write("Test2.txt")
# f.write("Second.py")
# f.close()



#8. binary data (images, videos, audio...etc)

# f1=open("azhar.jpg", "rb")
# f2=open("azhar2, jpg", "wb")
# img=f1.read()
# f2.write(img)
# f1.close()
# f2.close()



#7. isFile()
# import os
# fname=input("Enter file name")
# if os.path.exists(fname):
#     f=open(fname, "r")
#     data=f.read()
#     print(data)
#     f.close()
# else:
#     print("File doesn't exist")    

#6. r+, w+, a+

# f=open("Test.txt", "a+")
# f.write("\n Python is easy")
# f.seek(10)
# data=f.read()
# print(data)
# f.close()


# f=open("Test.txt", "w+")
# data=f.read()
# print(data)
# f.write("how are you\n")
# f.write("hi\n")
# f.seek(0)
# data=f.read()
# print(data)
# f.close

# f=open("Test.txt", "r+")
# f.write("python")
# data=f.read()
# print(data)
# f.write("End of reading")
# f.close()


#5. tell(), seek()

# f=open("Test.txt", "r")
# print(f.tell())
# data=f.read(4)
# print(data)
# print(f.tell())
# print("___________")
# data=f.read(10)
# print(data)
# print("___________")
# f.seek(0)
# data=f.read(20)
# print(data)
# f.close()


#4. with statement

# with open("Test.txt", "r") as f:
#     data=f.read()
#     print(data)
#     print("is file closed:", f.closed)

# print("is file closed:", f.closed)
# print("end of file")    


#3. read(), readline(), readlines()

# f=open("test.txt", "r")
# lines=f.readlines()
# print(lines)
# print(lines[2])


# line=f.readline()
# print(line)



# data=f.read(4)
# print(data)
# data=f.read(4)
# print(data)


# data=f.read()
# print(data)
# f.close()



#2. append --adding contain at the last one

# f=open("test.txt", "a")
# f.write("\n How are you")
# f.write("\n Where are you")
# # f.read() Error
# f.close()





#1. Write Mode -write() writelines

# l1=["python\n", "java\n", "DA"]
# f=open("ListFile.txt", "w")
# f.writelines(l1)
# f.close()



# f=open("Test.txt", "w")
# f.write("Hello World\n")
# f.write("Good afternoon Ajahar")
# f.close()




#properties of file object

# f=open("test.txt","w")
# print("Name of file:", f.name)
# print("Mode:", f.mode)
# print("is the file for reading:", f.readable())
# print("is the file for writable:", f.writable())
# # print("is the file is closed:", f.closed())
# f.close()
# print("__________")
# print("is the file closed:", f.closed)





# f=open("Test.txt", "w")
# f.write("Hello everyone\n")
# f.write("how are you")

# f.close()


# f = open("Test.txt", "r")
# f.close()