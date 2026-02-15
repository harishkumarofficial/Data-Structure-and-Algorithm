def reverse_string(value_string):

    s = list(value_string)
    l, r = 0, len(s)-1

    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1

    return "".join(s)


print(reverse_string("harish"))