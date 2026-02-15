"""
will return the first set value have not there in the second set value

"""

# set1 = {"apple", "banana", "cherry", "cherry"}
# set2 = {"google", "microsoft", "apple"}
#
# set3 = set1.difference(set2) # can use -
#
# print(set3)

set1 = {"apple", "banana", "cherry", "agdam"}
set2 = {"google", "microsoft", "apple"}
set3 = {"sageflare", "agam", "apple"}

set1.difference_update(set2, set3)

print(set1)