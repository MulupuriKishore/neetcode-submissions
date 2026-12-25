class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp={}
        def df(x,y):
            if y==len(t):
                return 1
            if x==len(s):
                return 0
            if (x,y) in dp:
                return dp[(x,y)]
            if s[x]==t[y]:
                dp[(x,y)]=df(x+1,y+1)+df(x+1,y)
            else:
                dp[(x,y)]=df(x+1,y)
            return dp[(x,y)]
        return df(0,0)
        