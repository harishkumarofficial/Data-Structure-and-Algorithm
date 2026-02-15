"""
    union is nothing but we can merge the to set or one set with the another list or tuple but no
 duplication
  """
set_1 = {1, 3, 4, 5, 6}
set_2 = {"34", 43, 4, 5, 1}
list_3 = [8, 10, 11, 2]
# new_set = set_1.union(set_2)
# new_set = set_1 | set_2 # its is the simple term

# print("new_set:", new_set)

new_set = set_1.union(set_2, list_3)
print("new_set:", new_set)