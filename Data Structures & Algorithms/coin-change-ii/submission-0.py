class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        d=[0]*(amount+1)
        d[0]=1
        for x in range(len(coins)-1,-1,-1):
            nd = [0]*(amount+1)
            nd[0]=1
            for a in range(1,amount+1):
                nd[a]=d[a]
                if a-coins[x]>=0:
                    nd[a]+=nd[a-coins[x]]
            d=nd
        return d[amount]
        