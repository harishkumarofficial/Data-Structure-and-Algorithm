# def palindrome(s):

#     print(len(s))
#     print(s[1])
#     s = s.lower()

#     l = 0
#     r = len(s)-1
#     while l < r:

#         if s[l] != s[r]:
#             return False
        
#         l += 1
#         r -= 1
    
#     return True

        
# print(palindrome("f2f"))


class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l = 0
        r = len(s)-1
        while l < r:
            
            while l < r and not self.alphanumeric(s[l]):
                l += 1

            while l < r and not self.alphanumeric(s[r]):
                r -= 1
                                
            print(s[l], s[r], l, r)
            if self.to_lower(s[l]) != self.to_lower(s[r]):
                return False

            l += 1
            r -= 1

        return True

    def alphanumeric(self, ch):
        return (
            ('a' <= ch <= 'z') or
            ('A' <= ch <= 'Z') or
            ('0' <= ch <= '9') 
        ) 

    def to_lower(self, ch):
        if 'A' <= ch <= 'Z':
            return chr(ord(ch)+32)
        return ch

s = Solution()
print(s.isPalindrome(s = "A man, a plan, a canal: Panama"))