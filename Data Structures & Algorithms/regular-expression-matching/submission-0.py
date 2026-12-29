class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        d={}

        def df(x,y):
            if (x,y) in d:
                return d[(x,y)]
            if x>=len(s) and y>=len(p):
                return True
            if y>=len(p):
                return False
            m = (x<len(s)) and (s[x]==p[y] or p[y]=='.')
            if y+1<len(p) and p[y+1]=='*':
                d[(x,y)] = (df(x,y+2) or (m and df(x+1,y)))
                return d[(x,y)]
            if m:
                d[(x,y)] = df(x+1,y+1)
                return d[(x,y)]
            d[(x,y)]=False
            return d[(x,y)]
        return df(0,0)
        