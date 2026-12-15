class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        output=0
        for p in range(len(s)-1,-1,-1):
            while p>=0 and s[p]==' ':
                p-=1
                continue
            while p>=0 and s[p]!=' ':
                p-=1
                output+=1
            return output