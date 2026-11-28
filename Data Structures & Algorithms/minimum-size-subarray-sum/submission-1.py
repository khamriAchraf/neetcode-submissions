class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i=0
        windowSum=0
        output=float('inf')
        for j in range(len(nums)):
            windowSum+=nums[j]
            while windowSum>=target:
                output=min(output, j-i+1)
                windowSum-=nums[i]
                i+=1
        if output == float('inf'): return 0
        return output
