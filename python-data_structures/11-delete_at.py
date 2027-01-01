#!/usr/bin/python3
def delete_at(my_list=[], idx=0):
    if 0 <= idx < len(my_list):
        del my_list[idx]
    return my_list

    # copy_list = my_list
    # ne_list = []
    # for i in range(len(my_list)):
    #     if idx != i:
    #         ne_list.append(my_list[i])
    # my_list = ne_list
    # return ne_list

    # new_list = []
    # for i in range(len(my_list)):
    #     if idx != i:
    #         new_list.append(my_list[i])
    # return new_list
