class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        currentprofit = 0 

        buy = 0
        sell = 1

        while sell < len(prices):

            if prices[buy] > prices[sell]:
                buy = sell
            else:
                currentprofit = prices[sell] - prices[buy]
            
            sell += 1

            maxprofit = max(maxprofit, currentprofit)
    

        return maxprofit
            