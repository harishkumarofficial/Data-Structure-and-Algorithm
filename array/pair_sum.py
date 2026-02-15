# def find_num(arr, target):
#
#     pair = []
#     n = len(arr)
#
#     for i in range(n):
#         print("i-------------Iter---------------", i)
#         for j in range(i+1, n):
#             print("j", j)
#             print("pairing:", i, j)
#
#             if arr[i] + arr[j] == target:
#                 pair.append((arr[i], arr[j]))
#     return  pair
#
# print(find_num([5, 2, 7, 4, 3, 8], 9))


class Solution:
    def twoSum(self, arr, target):
        # code here
        self.target = target
        self.arr = arr
        self.length_arr = len(arr)

        for i in range(self.length_arr):
            for j in range(i + 1, self.length_arr):
                if arr[i] + arr[j] == self.target:
                    return True
        return False

value = Solution()
print(value.twoSum([3,6], 9))
