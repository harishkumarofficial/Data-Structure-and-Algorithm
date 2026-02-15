def check_frequency(value):
    print("value:", value)
    empty_dict = {}

    for i in value:
        if i in empty_dict.keys():
            print("i---:", i)
            empty_dict[i] = 0
    return  empty_dict

print(check_frequency("haaaa"))