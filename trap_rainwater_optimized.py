def trap_rainwater_optimized(heights):
    if not heights:
        return 0  # Edge case: empty input

    left, right = 0, len(heights) - 1  # Two pointers
    max_left, max_right = heights[left], heights[right]  # Initial max heights
    total_water = 0

    print(f"\nGiven heights: {heights}\n")

    while left < right:
        print(f"Left Pointer = {left} (height={heights[left]}), Right Pointer = {right} (height={heights[right]})")
        print(f"Max Left = {max_left}, Max Right = {max_right}")

        if max_left < max_right:
            # Move left pointer
            left += 1
            max_left = max(max_left, heights[left])  # Update max_left dynamically
            water_at_i = max_left - heights[left]  # Water stored at 'left' index
            print(f"Moving Left Pointer to {left}, New Max Left = {max_left}, Water Trapped = {water_at_i}\n")
            total_water += max(0, water_at_i)  # Add positive water only
        else:
            # Move right pointer
            right -= 1
            max_right = max(max_right, heights[right])  # Update max_right dynamically
            water_at_i = max_right - heights[right]  # Water stored at 'right' index
            print(f"Moving Right Pointer to {right}, New Max Right = {max_right}, Water Trapped = {water_at_i}\n")
            total_water += max(0, water_at_i)  # Add positive water only

    print(f"Total trapped water: {total_water}")
    return total_water

# Example input
heights = [0, 1, 2, 0, 5, 3, 0, 4]
trap_rainwater_optimized(heights)
