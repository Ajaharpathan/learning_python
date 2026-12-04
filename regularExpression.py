import re

#1. Compile / finditer

pattern=re.compile("python")
s1="python is easy, python is cool"
match=pattern.finditer(s1)
for i in match:
    print("Start index:", i.start())
    print("Matched out:", i.group())
    print("End index:", i.end())