class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        r=[1]*n
        for _ in range(m-1):
            nr=[1]*n
            for x in range(n-2,-1,-1):
                nr[x]=nr[x+1]+r[x]
            r=nr
        return r[0]
        