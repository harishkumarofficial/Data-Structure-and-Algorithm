# python slicing

sample_list = [1, 2, 3, 4, 5, 6, 7]
print("using python slicing:", sample_list[::4])

def _inside_slicing(sample_list):
    list_length = len(sample_list)-1
    print(list_length)

    reverse_list = []
    while list_length >=0:
        print("current_index:", list_length)
        reverse_list.append(sample_list[list_length])
        list_length -= 5
    return reverse_list

my_custom_func = _inside_slicing(sample_list)
print(my_custom_func)
