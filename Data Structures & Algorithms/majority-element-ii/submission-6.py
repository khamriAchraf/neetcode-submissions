class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freqMap=defaultdict(int)
        output=[]
        for num in nums:
            freqMap[num]+=1
            if freqMap[num]>len(nums)//3 and num not in output:
                output.append(num)
                
        return output