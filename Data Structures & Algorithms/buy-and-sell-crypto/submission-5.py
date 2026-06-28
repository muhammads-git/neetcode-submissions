class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        best = 0

        for price in prices:
            buy = min(buy, price)
            best = max(best, price - buy)
        return best
        
