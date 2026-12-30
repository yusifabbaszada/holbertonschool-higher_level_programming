#!/usr/bin/python3
import sys

argv = sys.argv
count = len(argv) - 1

if __name__ == "__main__":
    if count == 0:
        print(0)
    else:
        s = 0
        for i in range(1, len(argv)):
            s = s + int(argv[i])
        print(s)
