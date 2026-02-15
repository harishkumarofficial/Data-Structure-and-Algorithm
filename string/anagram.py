# from fileinput import close
# letter_one = "listmn"
# list_letter_one =  list(letter_one)
#
# letter_two = "siltmn"
# list_letter_two =  list(letter_two)
#
# # for i in (len(letter_one) -1, -1, -1):
# for i in list_letter_one:
#     if len(letter_one) != len(letter_two):
#         print("False")
#         break
#     print("i:", i)
#     if i not in letter_two:
#         print("False")
#         break
#     print("True")



def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False

    # Convert second string to a list so we can "consume" characters
    str2_list = list(str2)

    for char in str1:
        if char in str2_list:
            str2_list.remove(char)  # remove one occurrence
        else:
            return False  # character not found or already used

    return True

# Test the function
print(is_anagram("listmn", "siltmn"))  # True
print(is_anagram("aab", "abb"))        # False



