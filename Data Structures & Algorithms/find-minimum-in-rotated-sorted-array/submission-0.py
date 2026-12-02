class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right=0, len(nums)-1
        while left<right:
            center=(left+right)//2
            if nums[center]>nums[right]:
                left=center+1
            else:
                right=center
        return nums[left]