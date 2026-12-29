#!/usr/bin/python3
def uppercase(str):
    yeni = ""
    for i in str:
        if 97 <= ord(i) <= 122:
            yeni += "{:c}".format(ord(i) - 32)
        else:
            yeni += "{:c}".format(ord(i))
    print(yeni)
