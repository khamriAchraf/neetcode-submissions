class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy=prices[0]
        maxProfit=0
        for i in range(len(prices)):
            minBuy=min(minBuy, prices[i])
            profit=prices[i]-minBuy
            maxProfit=max(profit, maxProfit)
        return maxProfit