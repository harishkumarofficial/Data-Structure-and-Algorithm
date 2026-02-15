class Solution:

    def identify_longest_substring(self, s: str):

        n = len(s)
        max_length = 0

        for i in range(n):
            seen = set()
            
            for j in range(i, n):

                if s[j] in seen:
                    break
                seen.add(s[j])
                max_length = max(max_length, j - i + 1)

        return max_length
    

value = Solution()
print(value.identify_longest_substring("bbbb"))