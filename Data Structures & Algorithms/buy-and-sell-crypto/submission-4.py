class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit: int = 0
        buy: int = prices[0]

        for price in prices[1:]:

            if price - buy > profit:
                profit = price - buy

            elif price < buy:
                buy = price

        return profit