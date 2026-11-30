import os
fname = input("Enter File Name")
if os.path.isfile(fname):
    print("File with name", fname,"exit")
    f=open(fname,"r")

    data = f.read()

    lines = data.splitlines()
    words = data.split()
    characters = len(data)

    print("Number of Lines:", len(lines))
    print("Number of Words:", len(words))
    print("Number of Characters:", characters)

    f.close()

else:
    print("File does not exist")
