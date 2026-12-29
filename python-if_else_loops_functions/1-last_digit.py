#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
x = number
if x >= 0:
    n = abs(number) % 10
else:
    n = abs(number) % 10 * (-1)
if n > 5 and x > 0:
    print("Last digit of {} is {} and is greater than 5".format(x, n))
elif n == 0:
    print("Last digit of {} is {} and is 0".format(x, n))
else:
    print("Last digit of {} is {} and is less than 6 and not 0".format(x, n))
