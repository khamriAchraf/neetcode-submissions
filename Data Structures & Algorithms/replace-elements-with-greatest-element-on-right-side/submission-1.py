class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        greatest=0
        output=[0]*len(arr)
        for i in range(len(arr)-2,-1,-1):
            greatest=max(greatest, arr[i+1])
            output[i]=greatest
        output[-1]=-1
        return output