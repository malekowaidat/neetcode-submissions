class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        rightSell = 1
        leftBuy = 0
        maxProfit = 0
        while rightSell < len(prices):
            if prices[rightSell] > prices[leftBuy]:
                profit = prices[rightSell] - prices[leftBuy]
                maxProfit = max(profit, maxProfit)
            else:
                leftBuy = rightSell
            rightSell += 1
        return maxProfit