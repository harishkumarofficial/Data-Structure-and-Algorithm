# 1️⃣ Find the Maximum and Minimum in an Array
# Input: [3, 5, 1, 8, 4]
# Output: Max = 8, Min = 1

# def max_min_array(given_array):

#     max_return_value = max(given_array)
#     min_return_value = min(given_array)

#     print(f"max_return_value:", max_return_value,  "min_return_value:", min_return_value)


# given_array = [3, 5, 1, 8, 4]
# max_min_array(given_array)
        

# Loop based
def max_min_array(given_array):

    max = given_array[0]
    min = given_array[0]

    for i in given_array:
        if i < min:
            min = i
        
        if i > max:
            max = i
    return max, min

# given_array = [3, 5, 1, 8, 4]
# max_min_array(given_array)


given_array = [3, 5, 1, 8, 4]
result = max_min_array(given_array)
     
print("Maximum Value:", result[0])
print("Minimum Value:", result[1])