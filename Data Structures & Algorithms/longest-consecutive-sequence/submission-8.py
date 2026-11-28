class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        dict=set(nums)
        maxLength=1
        for num in nums:
            if num-1 not in dict:
                length=1
                while num+1 in dict:
                    length+=1
                    num+=1
                maxLength=max(maxLength, length)
        return maxLength