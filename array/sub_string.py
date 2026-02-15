def get_string(arr):

    new_value = ""
    n = len(arr)
    seen = []
    bp = None
    for i in range(n):
        print("i:", arr[i])
        if not arr[i] in seen:
            new_value += arr[i]
            seen.append(arr[i])
        else:

            bb = i
            new_value = ""
            seen = []

        print("bp:", bp)

    return len(new_value)

input = "acdb bhtidbf"
print(get_string(input))