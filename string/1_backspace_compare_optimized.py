def backspace_compare(s, t):
    def get_next_valid_char(string, index):
        skip = 0
        print(f"\n[get_next_valid_char] Entering for string='{string}', index={index}")
        while index >= 0:
            print(f"  Checking: string[{index}] = '{string[index]}', skip={skip}")
            if string[index] == '#':
                skip += 1
                print(f"    Found '#'. skip incremented → {skip}")
            elif skip > 0:
                skip -= 1
                print(f"    Skipping char '{string[index]}'. skip decremented → {skip}")
            else:
                print(f"    Returning valid index: {index} ('{string[index]}')")
                return index
            index -= 1
        print("    No valid character found, returning -1")
        return -1

    i, j = len(s) - 1, len(t) - 1
    print(f"\nInitial i = {i}, j = {j}")

    while i >= 0 or j >= 0:
        print(f"\n[Main Loop] Current i = {i}, j = {j}")
        i = get_next_valid_char(s, i)
        j = get_next_valid_char(t, j)
        print(f"[Main Loop] After resolving → i = {i}, j = {j}")

        if i < 0 and j < 0:
            print("Both strings fully processed → returning True")
            return True
        if i < 0 or j < 0:
            print("Only one string processed → returning False")
            return False
        if s[i] != t[j]:
            print(f"Characters do not match: s[{i}] = '{s[i]}', t[{j}] = '{t[j]}' → returning False")
            return False

        print(f"Characters match: s[{i}] = '{s[i]}', t[{j}] = '{t[j]}'")
        i -= 1
        j -= 1

    print("End of loop → returning True")
    return True

lets_compare = backspace_compare("kjfdk##", "kjfdk##")
print("\nFinal result:", lets_compare)
