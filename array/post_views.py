def get_matching_value(arr, sum):
    n = len(arr)
    output = []
    for i in range(n):
        for j in range(n-i):
            if arr[i] + arr[j] == sum:
                print("i:", i, "j", j)
                output.append([i, j])

    return output

input = [3, 2, 7, 6, 11, 15]
sum = 9

print(get_matching_value(input, sum))