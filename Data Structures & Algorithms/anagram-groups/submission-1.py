class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def computeFrequencyList(word: str) -> List[int]:
            frequencyList = [0]*26
            for char in word:
                frequencyList[ord(char)-ord('a')]+=1
            return tuple(frequencyList)
        
        anagrams={}
        for word in strs:
            frequencyList=computeFrequencyList(word)
            if frequencyList not in anagrams.keys():
                anagrams[frequencyList]=[word]
            else:
                anagrams[frequencyList].append(word)
        
        return list(anagrams.values())
