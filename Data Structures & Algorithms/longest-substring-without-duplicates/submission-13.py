class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        sub={s[0]}
        i,j=0,1
        longest=1
        while j<len(s):
            if not s[j] in sub:
                sub.add(s[j])
                longest=max(longest, len(sub))

                j+=1
            else:
                sub.remove(s[i])
                i+=1
        return longest
