#!/usr/bin/python3
def uppercase(str):
    s = ""
    for i in str:
        yeni = ord(i)
        if ord(i) > 96 and ord(i) < 123:
            yeni = yeni - 32
        s += "{}".format(chr(yeni))
    return s


print(uppercase(input()))
