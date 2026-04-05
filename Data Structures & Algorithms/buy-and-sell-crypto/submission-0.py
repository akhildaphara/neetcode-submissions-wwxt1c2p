class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = prices[0]
        max = prices[0]
        profit = 0
        for i in range(1,len(prices)):
            if prices[i] < min:
                lp = max-min
                if profit < lp:
                    profit = lp
                min = prices[i]
                max = prices[i]
            if prices[i] > max:
                max = prices[i]
        if profit < max - min:
            profit = max - min
        return profit


        