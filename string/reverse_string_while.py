def reverse_string_while(input_string: str) -> str:
    final_val = ""
    len_in_string = len(input_string)-1

    while len_in_string >= 0:
        final_val += input_string[len_in_string]
        len_in_string -= 1

    return  final_val

print(reverse_string_while("harish"))