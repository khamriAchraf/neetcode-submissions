class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def eatingTime(k):
            return sum([(pile+k-1)//k for pile in piles])
                
        left, right=1, max(piles)
        while left<=right:
            center=(left+right)//2
            time=eatingTime(center)
            if time>h:
                left=center+1
            elif time<=h:
                right=center-1
        return left
