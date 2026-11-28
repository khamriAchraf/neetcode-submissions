class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars={}
        for char in s:
            if not char in chars.keys():
                chars[char]=1
            else:
                chars[char]+=1
        for char in t:
            if not char in chars.keys():
                return False
            else:
                chars[char]-=1
        
        return all(count == 0 for count in chars.values())