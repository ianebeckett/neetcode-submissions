class Solution:
    def maxProfit(self, prices: List[int]) -> int:
       max_profit = 0
       buy_at = 0
       for i in range(len(prices)):
        if prices[i] < prices[buy_at]:
            prices[buy_at] = prices[i]
        if prices[i] - prices[buy_at] > max_profit:
            max_profit = prices[i] - prices[buy_at] 
       return max_profit