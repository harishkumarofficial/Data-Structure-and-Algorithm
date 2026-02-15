"""
    set update function is nothing but we can merge one set with the another list or tuple but no
 duplication
  """
set_1 = {1, 3, 4, 5, 6}
set_2 = {"34", 43, 4, 5, 1}
set_1.update(set_2)
set_3 = set_1.update(set_2)

# new_set = set_1 | set_2 # its is the simple term

print("set_1:", set_1)
print("set_1:", set_1)
print("set_3:", set_3)
