class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freqMap=defaultdict(int)
        output=set()
        for num in nums:
            freqMap[num]+=1
            if freqMap[num]>len(nums)//3:
                output.add(num)
                
        return list(output)