def optimized_intersection(arr1, arr2):
    return list(set(arr1) & set(arr2))  # Using set intersection

# Example Input
arr1 = [1, 5, 2, 5, 4, 3, 2]
arr2 = [4, 5, 9]

result = optimized_intersection(arr1, arr2)
print("Optimized Intersection of Arrays:", result)
