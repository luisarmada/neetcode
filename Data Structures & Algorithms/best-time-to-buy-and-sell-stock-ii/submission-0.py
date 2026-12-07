class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        #just sell when you get anything bigger

        hold = prices[0]
        profit = 0

        for p in prices:
            if p < hold:
                hold = p
            else:
                profit += p - hold
                hold = p
        
        return profit
        