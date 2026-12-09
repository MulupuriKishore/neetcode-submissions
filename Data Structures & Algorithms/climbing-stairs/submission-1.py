class Solution:
    def climbStairs(self, n: int) -> int:
        if n<2:
            return n
        d = [0]*n
        d[0]=1
        d[1]=2
        for x in range(2,n):
            d[x] = d[x-1]+d[x-2]
        return d[n-1]
