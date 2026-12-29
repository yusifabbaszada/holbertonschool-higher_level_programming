#!/usr/bin/python3
def uppercase(str):
    for i in str:
        yeni = ord(i)
        if ord(i) > 96 and ord(i) < 123:
            yeni = yeni - 32
        print("{}".format(chr(yeni)), end="")
    return ""
