# Version :1 (OWN)

# def backspace_compare(s) :
#     s_length = len(s)
#     convert_list = list(s)
#     final_char_list = []
#     last_index = 0
#     for i in range(0, s_length):
#         if convert_list[i] == '#':
#             print("#")
#             if last_index >= 1:
#                 print(">")
#                 final_char_list.pop(last_index-1)
#                 print("removal done")
#                 last_index -= 1
#         else:
#             final_char_list.append(convert_list[i])
#             last_index += 1
#
#         print("final_char_list:", final_char_list)
#         print("last_index:", last_index)
#
#     return ''.join(final_char_list)
#
# s1 = backspace_compare("ab#c")
# s2 = backspace_compare("ad#c#")
#
# print(s1==s2)

def process_string(s):
    result = []
    for char in s:
        if char == "#":
            if result:
                result.pop()
        else:
            result.append(char)
    return "".join(result)

def backspace_compare(s, t):
    return process_string(s) == process_string(t)

# Test cases
print(backspace_compare("ab#c", "ad#c"))    # True -> both become "ac"
print(backspace_compare("a##c", "#a#c"))    # True -> both become "c"
print(backspace_compare("a#c", "b"))        # False -> "c" vs "b"

