import os
print(os.getcwd())
print("-------------")


#7. walk
for dirpath, dirname, filenames in os.walk('.'):
    print(dirpath)
    print(dirname)
    print(filenames)
    print("------------")

#6. copy
# os.popen('copy Test.txt ListFile.txt')


#5. listDirectory 
# print(os.listdir("C:\learningpython\learning_python"))


#4. rename
# os.rename("Ajahar", "Ajju")


#3. remove directory

# os.rmdir("Ajahar/Python")
# os.removedirs("Fortune/Django")



#2. changeDirectory
# os.chdir("C:\pythononline")
# print(os.getcwd())
# print("---------------")
# os.chdir("C:\learningpython\learning_python")
# print(os.getcwd())
# print("---------------")
# f=open("Test.txt", "r")
# d=f.read()
# print(d)
# f.close()


#1.create directory

#os.mkdir("Ajahar")
# os.makedirs("Ajahar/Python")
# os.makedirs("Fortune/Django")
# os.mkdir("Pathan")
