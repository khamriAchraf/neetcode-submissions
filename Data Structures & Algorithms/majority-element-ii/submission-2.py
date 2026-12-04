class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freqMap=defaultdict(int)
        for num in nums:
            freqMap[num]+=1
        
        output=[]
        for num in freqMap:
            if freqMap[num]>len(nums)//3:
                output.append(num)
        return output