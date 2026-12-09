class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        d = [0 for _ in range(n)]
        if n==1:
            return 1
        if n==2:
            return 2
        d[0]=1
        d[1]=2
        for x in range(2,n):
            d[x] = d[x-1]+d[x-2]
        return d[n-1]
