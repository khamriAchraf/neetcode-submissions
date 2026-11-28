class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        vector = [0]*26
        for char in s:
            vector[ord(char)-ord('a')]+=1
        for char in t:
            vector[ord(char)-ord('a')]-=1
        return vector == [0]*26