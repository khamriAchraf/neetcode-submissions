class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap=defaultdict(int)
        for num in nums:
            freqMap[num]+=1
        return sorted(freqMap, reverse=True, key=freqMap.get)[:k]