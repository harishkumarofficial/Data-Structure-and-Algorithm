# Question: Find the Second Largest Distinct Number in a List
#
# Write a function second_largest(nums) that returns the second largest distinct number in a list of integers.
#
# Requirements:
#
# If nums is not a list, return None.
#
# The function should return the second largest distinct number in the list.
#
# If there is no second distinct number (for example, all elements are equal or the list has fewer than 2 elements), return None.
#
# The list can contain positive or negative integers.

def second_largest(nums):
    if not isinstance(nums, list):
        return None

    first = None      # largest
    second = None     # second largest distinct

    for x in nums:
        # Case 1: first time or found new largest
        if first is None or x > first:
            if first is not None and x != first:
                second = first
            first = x

        # Case 2: x is between first and second (and distinct from first)
        elif x != first and (second is None or x > second):
            second = x

    return second

print(second_largest([2, 5, 1, 5, 4]))   # 4
print(second_largest([9, 9]))            # None
print(second_largest([1]))               # None
print(second_largest([-5, -2, -7]))      # -5
print(second_largest([3, 3, 3, 3]))      # None
print(second_largest([1, 2]))            # 1
print(second_largest([0, -1, -1, -2]))   # -1
