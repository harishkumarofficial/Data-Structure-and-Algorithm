""""
will return the value should not there in the both sets as well
"""

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2) # can use ^

print(set3)