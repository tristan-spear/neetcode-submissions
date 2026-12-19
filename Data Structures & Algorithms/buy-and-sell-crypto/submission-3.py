class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        buy = prices[0]
        tempProfit = 0
        profit = 0 # default to zero

        for price in prices[1:]:

            tempProfit = price - buy

            if tempProfit > profit:

                profit = tempProfit

            elif price < buy:

                buy = price

        return profit
