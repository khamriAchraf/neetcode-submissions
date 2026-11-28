class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        i,j=0,0
        lastIndex={}
        for i in range(len(nums)):
            if nums[i] in lastIndex and i-lastIndex[nums[i]]<=k:
                return True
            lastIndex[nums[i]]=i
        return False
            