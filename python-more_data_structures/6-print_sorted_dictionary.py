#!/usr/bin/python3
def print_sorted_dictionary(a_dictionary):
    new_dict = sorted(a_dictionary.items())
    for i in range(len(new_dict)):
        print("{}: {}".format(new_dict[i][0], new_dict[i][1]))
