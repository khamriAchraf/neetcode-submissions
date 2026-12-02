class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right= 0, len(nums)-1
        while left<=right:
            center=(left+right)//2
            if nums[center]==target:
                return center
            if nums[center]<nums[right]:
                # sorted half
                if nums[center]<=target<=nums[right]:
                    left=center+1
                else:
                    right=center
            else:
                # This is the sorted half
                if nums[left]<=target<=nums[center]:
                    right=center
                else:
                    left=center+1

        return -1