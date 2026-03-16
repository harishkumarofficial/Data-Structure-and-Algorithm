# ctr = 0   # define global variable first

# class Recursive:

#     def recursive(self):
#         global ctr
#         print(ctr)
#         ctr += 1

#         if ctr < 995:      # stopping condition (VERY IMPORTANT)
#             self.recursive()

# rec = Recursive()
# rec.recursive()

import sys
print(sys.getrecursionlimit())