class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet=set(nums)
        longest=0
        for num in numSet:
            if num-1 in numSet:
                continue
            i=1
            while num+i in numSet:
                i+=1
            longest=max(i, longest)
        return longest 