def first_non_repeating_brute(s):
    n = len(s)
    print("s:", type(s))

    # Iterate through each character in string
    for i in range(n):
        print("i:", i)
        count = 0
        for j in range(n):  # Nested loop for counting occurrences
            print("j:", j)
            if s[i] == s[j]:
                count += 1

        print("count:", count)
        if count == 1:  # Found first non-repeating character
            return s[i]

    return '$'  # No unique character found

# Example Test Cases
print(first_non_repeating_brute("geeksforgeeks"))  # Output: 'f'
print(first_non_repeating_brute("abcdabc"))        # Output: 'd'
print(first_non_repeating_brute("aabbcc"))         # Output: '$'
