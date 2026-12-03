class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freqMap=defaultdict(int)
        for num in nums:
            freqMap[num]+=1
            if freqMap[num]>len(nums)//2:
                return num