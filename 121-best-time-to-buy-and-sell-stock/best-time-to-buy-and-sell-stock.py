class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        min_price = prices[0]
        for buy in prices:
            if min_price > buy:
                min_price = buy
            if buy - min_price > max_profit:
                max_profit = buy - min_price

        return max_profit
                  