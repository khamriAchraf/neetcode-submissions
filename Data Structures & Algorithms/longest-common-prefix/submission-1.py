class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix=min(strs, key=len)
        for i in range(len(prefix)-1,-1,-1):
            for string in strs:
                if string[i]!=prefix[i]:
                    prefix=prefix[0:i]
                    break
                
        
        return prefix