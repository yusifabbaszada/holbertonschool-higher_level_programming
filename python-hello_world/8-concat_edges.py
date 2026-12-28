#!/usr/bin/python3
str = "Python is an interpreted, interactive, object-oriented programming\
 language that combines remarkable power with very clear syntax"
str = str[39:str.find("la")] + str[str.find("with"):str.find("very")] + str[:7]
print(str)
