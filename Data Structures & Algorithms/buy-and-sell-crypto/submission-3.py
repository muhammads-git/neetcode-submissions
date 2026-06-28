class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return []
            
        maxProfit  = 0
        currProfit = 0
        for i in range(len(prices)):
            buy = prices[i]
            for j in range(i + 1,len(prices)):
                currProfit = prices[j] - buy
                maxProfit = max(currProfit,maxProfit)
        return maxProfit
        
