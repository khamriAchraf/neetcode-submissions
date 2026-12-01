class Solution:
    def arrangeCoins(self, n: int) -> int:
        length=1
        rows=0
        while n>=length:
            n-=length
            rows+=1
            length+=1
        return rows