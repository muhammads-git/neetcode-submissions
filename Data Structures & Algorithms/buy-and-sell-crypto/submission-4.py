class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return []
        
        l = 0
        r = 1
        currProfit = 0
        maxProfit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                currProfit = prices[r] - prices[l]
                maxProfit = max(maxProfit,currProfit)
                
            else:
                l = r
            r += 1
        return maxProfit        
        
