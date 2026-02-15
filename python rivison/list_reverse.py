# this is how python list.reverse() function internally works
def list_reverser(lit):
    left = 0
    right = len(lit) -1 # because len start from 1
    while left < right:
        print("list:", left)
        lit[left], lit[right] = lit[right], lit[left]
        left += 1
        right -= 1
    return  lst

lst = [1, 2, 3, 4, 5, 6]
print(list_reverser(lst))