class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        maxSell  = 0
        for i in range(n):
            buy = prices[i]
            sell = buy - prices[i+1]
            maxSell = (maxSell, sell)
            
        return maxSell
            
        