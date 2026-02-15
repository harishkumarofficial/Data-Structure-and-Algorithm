def intersection_of_arrays(arr1, arr2):
    # Always use the smaller array as the lookup set
    if len(arr1) > len(arr2):
        arr1, arr2 = arr2, arr1  # Swap to ensure arr1 is the smaller array

    # Convert the larger array into a set for quick lookups
    set_large = set(arr2)
    print("set_large:", set_large)

    # Iterate over the smaller array to reduce lookups
    result_set = set()
    print("result_set:", result_set)

    for num in arr1:  # Iterate over the smaller array
        if num in set_large:
            result_set.add(num)  # Add only unique values

    return list(result_set)  # Convert to list for output


# Example Input
arr1 = [1, 5, 2, 5, 4, 3, 2]  # Smaller array
arr2 = [4, 5, 9]  # Larger array

# Function Call
result = intersection_of_arrays(arr1, arr2)

print("Intersection of the Arrays:", result)
