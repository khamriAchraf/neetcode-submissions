class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams={}
        for str in strs:
            
            vector=[0]*26
            for char in str:
                vector[ord(char)-ord('a')]+=1
            if tuple(vector) in anagrams:
                anagrams[tuple(vector)].append(str)
            else:
                anagrams[tuple(vector)]=[str]
        return list(anagrams.values())