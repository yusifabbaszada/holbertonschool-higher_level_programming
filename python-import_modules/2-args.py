#!/usr/bin/python3
y = input()
ourl = []
p = 0
for i in y.split():
    p += 1
    ourl.append(i)
if p != 1:
    print("{} arguments:".format(p))
    for j in range(len(ourl)):
        print("{}: {}".format(j + 1, ourl[j]))
else:
    print("{} argument:".format(p))
    for j in range(len(ourl)):
        print("{}: {}".format(j + 1, ourl[j]))
