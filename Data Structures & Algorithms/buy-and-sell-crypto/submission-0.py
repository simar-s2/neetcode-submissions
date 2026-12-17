class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        low = 0
        high = 1
        
        while high < len(prices):
            if prices[low] < prices[high]:
                profit = prices[high] - prices[low]
                maxprofit = max(maxprofit, profit)
            else:
                low = high
            high += 1

        return maxprofit
            