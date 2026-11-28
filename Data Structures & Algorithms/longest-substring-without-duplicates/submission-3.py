class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        i, j= 0,1
        longest = 1
        substring = s[0]
        while j<len(s):
            if s[j] in substring:
                longest=max(longest, len(substring))
                i+= 1
                substring=substring[1:]
            else:
                substring+=s[j]
                j+=1
                longest = max(longest, len(substring))
        return longest