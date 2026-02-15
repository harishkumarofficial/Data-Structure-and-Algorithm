def frequency_count(arr):
    # Dictionary to store frequency of each element
    freq_map = {}
    print("freq_map_initial:", freq_map)

    # Iterating through each element in the array
    for num in arr:
        if num in freq_map:
            freq_map[num] += 1  # If exists, increment count
            print("freq_map:", freq_map)
        else:
            print("freq_map_else:", freq_map)
            freq_map[num] = 1  # If not, initialize with 1

    return freq_map  # Return the frequency dictionary

# Input array
arr = [1, 2, 2, 5, 1, 6, 5, 2, 9]

# Calling function
result = frequency_count(arr)

# Printing result
print("Element Frequency Count:")
for key, value in result.items():
    print(f"{key} -> {value}")
