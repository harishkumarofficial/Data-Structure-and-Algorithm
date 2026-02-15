class Solution:

    def comparision(self, s, t):
        print(s)
        print(t)
        print(self.helper_function(s), self.helper_function(t))
        return self.helper_function(s) == self.helper_function(t)
    
    def helper_function(self, si):
        print("helper_function:", si)
        s = []
        for ch in si:
            print("ch:", ch)
            if ch != "#":
                s.append(ch)
            else:
                if s:
                    s.pop()
        print(s)
        
        return "".join(s)                


c = Solution()
print(c.comparision("a#c", "b"))