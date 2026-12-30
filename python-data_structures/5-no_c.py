#!/usr/bin/python3
def no_c(my_string):
    new_s = ""
    for i in my_string:
        if i != 'c' and i != 'C':
            new_s += i
        else:
            continue
    return new_s
