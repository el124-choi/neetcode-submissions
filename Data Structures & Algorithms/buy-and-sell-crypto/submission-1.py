class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        sell = prices[0]
        maxProfit = 0
        for i in range(1, len(prices)):
            if prices[i] < buy:
                buy = prices[i]
                sell = prices[i]
            elif prices[i] > sell:
                sell = prices[i]
            if sell-buy > maxProfit:
                maxProfit = sell-buy
        return maxProfit  