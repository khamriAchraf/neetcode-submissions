class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        output=set()
        for a in range(len(nums)-3):
            for b in range(a+1, len(nums)-2):
                complement={}
                for c in range(b+1, len(nums)):
                    targ=target-nums[a]-nums[b]-nums[c]
                    if targ in complement:
                        output.add(tuple([nums[a], nums[b], nums[c], targ]))
                    else:
                        complement[nums[c]]=c
        return [list(element) for element in output]