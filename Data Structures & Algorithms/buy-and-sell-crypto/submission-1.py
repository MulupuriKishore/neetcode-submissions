class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=0
        j=1
        mp=0
        while j<len(prices):
            if prices[j] - prices[i]>0:
                p=prices[j]-prices[i]
                mp=max(mp,p)
            else:
                i=j
            j+=1
        return mp
        

        