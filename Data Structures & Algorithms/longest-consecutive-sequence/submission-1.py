class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet=set(nums)
        longest=0
        for num in nums:
            if num-1 in numSet:
                continue
            consecutive=1
            while num+consecutive in numSet:
                consecutive+=1
            longest=max(longest, consecutive)
        return longest
            