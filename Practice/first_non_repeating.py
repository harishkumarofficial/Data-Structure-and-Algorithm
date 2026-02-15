def first_non_repeating(s):
    # Step 1: Create a frequency dictionary
    char_count = {}

    for char in s:
        char_count[char] = char_count.get(char, 0) + 1  # Increment frequency

    print("char_count:", char_count)

    # Step 2: Find the first non-repeating character
    for char in s:
        if char_count[char] == 1:  # First unique character
            return char

    return '$'  # No unique character found

# Example Test Cases
s1 = "geeksforgeeks"
s2 = "abcdabc"
s3 = "aabbcc"

print(first_non_repeating(s1))  # Output: 'f'
print(first_non_repeating(s2))  # Output: 'd'
print(first_non_repeating(s3))  # Output: '$' (Driver code outputs -1)
