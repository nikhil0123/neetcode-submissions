class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy=float('inf')
        current=0
        maxx=0
        for i in range (len(prices)):
            if prices[i]<buy:
                buy=prices[i]
            current=prices[i]-buy
            maxx=max(current,maxx)
        return maxx
