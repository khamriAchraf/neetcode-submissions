class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left, right=0, num
        while left<=right:
            center=(left+right)//2
            if center*center==num:
                return True
            elif center*center>num:
                right=center-1
            else:
                left=center+1
        return False