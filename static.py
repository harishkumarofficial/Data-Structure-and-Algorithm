import sys

my_list = []
print(f"Initial size: {sys.getsizeof(my_list)} bytes")

for i in range(100):
    my_list.append(i)
    print(f"Size after adding {i+1} elements: {sys.getsizeof(my_list)} bytes")
