# Max value
arr = [1, 2, 90, 4, 5]

max_value = arr[0]
for num in arr:
    if num > max_value:
        max_value = num

print("max_value:", max_value)