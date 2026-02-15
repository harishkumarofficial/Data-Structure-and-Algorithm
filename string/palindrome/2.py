def reverse_string(input_string):

    reversed_value = ""
    length_of_the_input_value = len(input_string)-1

    while length_of_the_input_value >= 0:
        reversed_value += input_string[length_of_the_input_value]
        length_of_the_input_value -=1
    return reversed_value == input_string

print(reverse_string("harcah"))