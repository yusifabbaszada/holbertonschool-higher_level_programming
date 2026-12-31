#!/usr/bin/python3
def delete_at(my_list=[], idx=0):
    # copy_list = my_list
    new_list = []
    for i in range(len(my_list)):
        if idx != i:
            new_list.append(my_list[i])
    my_list = new_list
    return new_list

    # new_list = []
    # for i in range(len(my_list)):
    #     if idx != i:
    #         new_list.append(my_list[i])
    # return new_list
