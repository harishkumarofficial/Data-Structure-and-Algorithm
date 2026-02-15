s = input("Hello enter the word:")
length_s = len(s)
print("length:", length_s)
reversed_string = ''

# for i in range(length_s):
for i in range(length_s-1, -1, -1):
    value = s[i]
    print("value:", value)

    reversed_string = reversed_string+(value)

print("reversed_string:", reversed_string)


