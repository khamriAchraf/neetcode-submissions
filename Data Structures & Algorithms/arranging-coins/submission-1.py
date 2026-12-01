class Solution:
    def arrangeCoins(self, n: int) -> int:
        left, right=0,n
        while left<=right:
            center=(left+right)//2
            if center*(center+1)/2>n:
                right=center-1
            elif center*(center+1)/2<n:
                left=center+1
            else:
                return center
        return right