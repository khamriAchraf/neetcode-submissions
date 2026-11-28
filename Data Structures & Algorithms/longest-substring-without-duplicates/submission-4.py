class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        i, j= 0,1
        longest = 1
        substring = set(s[0])
        while j<len(s):
            if s[j] in substring:
                longest=max(longest, len(substring))
                substring.remove(s[i])
                i+= 1
            else:
                substring.add(s[j])
                j+=1
                longest = max(longest, len(substring))
        return longest