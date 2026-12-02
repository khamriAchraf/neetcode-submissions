class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def canShip(capacity):
            currentLoad = 0
            daysNeeded = 1
            for weight in weights:
                if currentLoad + weight > capacity:
                    daysNeeded += 1
                    currentLoad = weight
                else:
                    currentLoad += weight

                if daysNeeded > days:
                    return False
            return True
                
        left, right=max(weights), sum(weights)
        while left<=right:
            center=(left+right)//2
            if canShip(center):
                right=center-1
            else:
                left=center+1
        return left