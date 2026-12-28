class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        buy = prices[0]
        profit = 0

        for i in range(1, n):

            buy = min(buy, prices[i])
            profit = max(profit, prices[i] - buy)

        return profit