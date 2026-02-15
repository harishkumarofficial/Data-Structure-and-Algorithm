# # Recursive function to print numbers from 1 to n
# def func(n):
#     if n > 0:  # Base condition to stop recursion
#         print("n")
#         func(n - 1)  # Recursive call first
#         # print("n before printing")
#
#         print(n, end=" ")  # Print the number after recursion
#
# # Example usage
# print("\nOutput of func(n) in reverse order:")
# func(3)  # Calling function with example input

# def countdown(n):
#     if n > 0:
#         print(f"Going Down: {n}")  # Print before recursion
#         countdown(n - 1)  # Recursive call
#         print(f"Coming Up: {n}")  # Print after recursion
#
# # Call function
# countdown(3)

def sum_and_print(n):
    if n == 0:
        return 0
    else:
        result = n + sum_and_print(n - 1)
        return result

print(sum_and_print(3))