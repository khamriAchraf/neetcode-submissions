class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left=[1,nums[0]]
        for i in range(2,len(nums)):
            left.append(left[i-1]*nums[i-1])
        nums.reverse() 
        right=[1,nums[0]]
        for i in range(2,len(nums)):
            right.append(right[i-1]*nums[i-1])
        right.reverse()
        output=[]
        for i in range(len(nums)):
            output.append(left[i]*right[i])
        return output