#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):

    tuple_a = (tuple_a + (0, 0))[:2]
    tuple_b = (tuple_b + (0, 0))[:2]

    return (tuple_a[0] + tuple_b[0], tuple_a[1] + tuple_b[1])
    # result = []
    # length = min(len(tuple_a), len(tuple_b))

    # for i in range(length):
    #     if i < len(tuple_a) and i < len(tuple_b):
    #         result.append(tuple_a[i] + tuple_b[i])
    #     elif i < len(tuple_a):
    #         result.append(tuple_a[i])
    #     else:
    #         result.append(tuple_b[i])

    # return tuple(result)
