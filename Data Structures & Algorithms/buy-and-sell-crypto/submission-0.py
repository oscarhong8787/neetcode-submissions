class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum=0
        minimum=prices[0]
        for i in range(1, len(prices)):
            if prices[i-1]<minimum: minimum=prices[i-1]
            if prices[i]-minimum>maximum: maximum=prices[i]-minimum
        return maximum