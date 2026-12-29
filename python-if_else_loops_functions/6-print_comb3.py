#!/usr/bin/python3
p = 0
for j in range(1, 18, 2):
    for i in range(80):
        if f"{i:02d}"[0] == str(p):
            print("{:02d}".format(i), end=", ")
    p += 1
print(89)
