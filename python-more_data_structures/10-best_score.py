#!/usr/bin/python3

def best_score(a_dictionary):
    if not a_dictionary:
        return None

    maxd = max(a_dictionary.values())

    for key, value in a_dictionary.items():
        if value == maxd:
            return key




# #!/usr/bin/python3
# def best_score(a_dictionary):
#     if a_dictionary != None:
#         maxd = max(list(a_dictionary.values()))
#         keyd = ""
#         k = 0
#         for i in a_dictionary.items():
#             if i == maxd:
#                 keyd = list(a_dictionary.keys())[k]
#                 break
#             k += 1
#         return keyd
#     else:
#         return None
