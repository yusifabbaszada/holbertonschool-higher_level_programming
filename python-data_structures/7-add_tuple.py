#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    result = []
    length = max(len(tuple_a), len(tuple_b))

    for i in range(length):
        x = tuple_a[i] if i < len(tuple_a) else 0
        y = tuple_b[i] if i < len(tuple_b) else 0

        result.append(x + y)

    return tuple(result)
