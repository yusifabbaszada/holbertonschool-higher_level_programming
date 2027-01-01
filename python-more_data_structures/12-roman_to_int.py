#!/usr/bin/python3
def roman_to_int(roman_string):
    if type(roman_string) != str:
        return "not a string"
    elif len(roman_string) == 0:
        return None
    x = 0
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    for i in range(len(roman_string) - 1):
        if roman[roman_string[i]] >= roman[roman_string[i + 1]]:
            x += roman[roman_string[i]]
        else:
            x -= roman[roman_string[i]]
    x += roman[roman_string[-1]]
    return x
