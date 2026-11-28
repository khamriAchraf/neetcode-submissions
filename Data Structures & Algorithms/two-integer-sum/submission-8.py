class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements={}
        for i in range(0,len(nums)):
            
            num=nums[i]
            if num not in complements.keys():
                complements[target-num]=i
            else:
                return [complements[num], i]