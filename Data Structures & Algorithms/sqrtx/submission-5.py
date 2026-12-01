class Solution:
    def mySqrt(self, x: int) -> int:
        if x==0: return 0
        if x==1: return 1
        left, right=1, x//2
        while left<=right:
            center=(left+right)//2
            if center*center==x:
                return center
            if center*center>x:
                right=center-1
            else:
                left=center+1
        return right
