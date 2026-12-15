class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp={}
        def df(i,buying):
            if i >= len(prices):
                return 0
            if (i,buying) in dp:
                return dp[(i,buying)]
            if buying:
                b=df(i+1,not buying) - prices[i]
                c=df(i+1,buying)
                dp[(i,buying)] = max(b,c)
            else:
                s=df(i+2,not buying)+prices[i]
                c=df(i+1,buying)
                dp[(i,buying)] = max(s,c)
            return dp[(i,buying)]
        return df(0,True)
        