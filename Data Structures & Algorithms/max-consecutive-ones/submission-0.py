class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        output=0
        cons=0
        for i, num in enumerate(nums):
            if num==1:
                cons+=1
            else:
                cons=0
            output=max(output, cons)
                
        return output