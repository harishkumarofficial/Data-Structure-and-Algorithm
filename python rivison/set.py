# sample_set = {"d", 2, 3}
# print("sample_set:", sample_set)
#
# sample_set.remove(32)
# print("sample_set:", sample_set)


# thisset = {"apple", "banana", "cherry"}
# newl = tuple(["kiwi", "orange", "banana"])
# thisset.add(newl)
#
# print(thisset)


# thisset = {"apple", "banana"}
# backup = thisset
#
# thisset.clear()
# print(backup)

set1 = {"apple", "banana", "cherry"}
set2 = ("google", "microsoft", "apple")

set3 = set1.intersection(set2)
print(set3)


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set2.difference(set1)

print(set3)