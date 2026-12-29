#!/usr/bin/python3
def remove_char_at(str, n):
    yeni = ""
    for i in str:
        if n <= len(str) and n >= 0:
            if i == str[n]:
                continue
        yeni += i
    return yeni
