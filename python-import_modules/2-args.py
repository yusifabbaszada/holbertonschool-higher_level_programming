#!/usr/bin/python3
import sys

argv = sys.argv
count = len(argv) - 1
if count != 1:
    print("{} arguments:".formar(count))
else:
    print("1 argument:")

for i in range(1, len(argv)):
    print("{}: {}".format(i, argv[i]))
