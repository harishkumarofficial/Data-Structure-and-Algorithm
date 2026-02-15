def is_replicated_substring(s, k):
    n = len(s)  # Find the length of the string
    print(f"String length: {n}")

    # Step 1: Check possible substring lengths
    for i in range(1, n // k + 1):  # Loop from 1 to (n // k)
        print(" i:",  i)

        if n % i == 0:  # Step 2: Ensure the substring length is a divisor of n
            substring = s[:i]  # Step 3: Extract the substring
            print("substring:", substring)

            print(f"Checking substring: '{substring}' (length {i})")

            # Step 4: Repeat the substring k times and check if it matches s
            if substring * k == s:
                print(f"Match found: '{substring}' * {k} == '{s}' ✅")
                return True, substring  # Step 5: Return the valid substring

    # If no valid substring is found
    print("No valid substring found ❌")
    return False, None


# Example Runs
s = "abcdsvdvdab"
k = 3
print(is_replicated_substring(s, k))  # Expected Output: (True, "ab")

#
# s = "abcabcabc"
# k = 3
# print(is_replicated_substring(s, k))  # Expected Output: (True, "abc")
#
# s = "abcd"
# k = 2
# print(is_replicated_substring(s, k))  # Expected Output: (False, None)
