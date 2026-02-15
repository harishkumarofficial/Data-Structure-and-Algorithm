input_word = input("Enter the word Happy to check:")

print("input_word:", input_word)

length_of_input_word = len(input_word)

reversed_word = ""
for i in range(length_of_input_word-1, -1, -1):
    reversed_word += input_word[i]

print("reversed_word:", reversed_word)

print(reversed_word==input_word)
