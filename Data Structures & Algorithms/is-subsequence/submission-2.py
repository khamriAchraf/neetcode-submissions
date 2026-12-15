class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s: return True
        char_t=0
        char_s=0
        while char_s<=len(s)-1 and char_t <= len(t)-1:
            if s[char_s]==t[char_t]:
                char_s+=1
                char_t+=1
            else:
                char_t+=1
        return char_s==len(s)