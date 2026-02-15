def max_water_two_pointers(heights):
    i, j = 0, len(heights) - 1  # Two pointers
    maxWV = 0
    max_pair = (0, 0)

    print(f"Initial heights: {heights}")
    print(f"Starting pointers: i={i}, j={j}")

    while i < j:
        # Calculate the shorter wall
        minWH = min(heights[i], heights[j])
        print(f"Current heights: heights[i]={heights[i]}, heights[j]={heights[j]}")
        print(f"Shorter wall (minWH): {minWH}")

        # Calculate the distance and water value
        distance = j - i
        print(f"Distance between indices: {distance}")
        wv = minWH * distance
        print(f"Water value (wv): {wv}")

        # Update maximum water value and pair if current is larger
        if wv > maxWV:
            maxWV = wv
            max_pair = (i, j)
            print(f"Updated maxWV: {maxWV}, Updated max_pair: {max_pair}")

        # Move the pointer with the shorter wall inward
        if heights[i] < heights[j]:
            print(f"Moving pointer i inward from {i} to {i + 1}")
            i += 1
        else:
            print(f"Moving pointer j inward from {j} to {j - 1}")
            j -= 1

    print(f"Final maximum water value: {maxWV}")
    print(f"Final indices of container: {max_pair}")
    return maxWV, max_pair


# Input array
heights = [1, 5, 7, 3, 2]
result = max_water_two_pointers(heights)
print("Maximum Water Value:", result[0])
print("Indices of Container:", result[1])
