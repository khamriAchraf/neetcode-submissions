class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyDict=defaultdict(int)
        for num in nums:
            frequencyDict[num]+=1
        
        def sortingFunc(key):
            return frequencyDict[key]

        sortedFrequencyDict=sorted(frequencyDict, key=sortingFunc ,reverse=True)

        return sortedFrequencyDict[:k]