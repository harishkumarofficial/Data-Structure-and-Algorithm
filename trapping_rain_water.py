def trap_rainwater_brute(heights):
    n = len(heights)
    total_water = 0  # This stores total trapped water

    print(f"\nGiven heights: {heights}\n")

    # Iterate through each index
    for i in range(n):
        print("i:", i)
        print("heights[:i+1:", heights[:i+1])
        left_max = max(heights[:i+1])  # Find the maximum height to the left
        print("heights[i:]:", heights[i:])
        right_max = max(heights[i:])   # Find the maximum height to the right
        water_at_i = min(left_max, right_max) - heights[i]  # Compute trapped water

        # Print log for debugging
        print(f"Index {i}:")
        print(f"  Height = {heights[i]}")
        print(f"  Max Left = {left_max}")
        print(f"  Max Right = {right_max}")
        print(f"  Water Trapped at {i} = {water_at_i}\n")

        if water_at_i > 0:
            total_water += water_at_i  # Add to total

    print(f"Total trapped water: {total_water}")
    return total_water

# Example input
heights = [0, 1, 2, 0, 5, 3, 0, 4]
trap_rainwater_brute(heights)
