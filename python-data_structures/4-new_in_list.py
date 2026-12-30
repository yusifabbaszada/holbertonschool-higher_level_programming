#!/usr/bin/python3
def new_in_list(my_list, idx, element):
    if -1 <= idx < len(my_list):
        new_list = []
        for i in my_list:
            if i == my_list[idx]:
                new_list.append(element)
                continue
            new_list.append(i)
        return new_list
    else:
        return my_list
