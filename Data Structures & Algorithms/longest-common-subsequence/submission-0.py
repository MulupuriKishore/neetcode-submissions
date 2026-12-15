class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp={}
        def df(x,y):
            if x==len(text1) or y==len(text2):
                return 0
            if (x,y) in dp:
                return dp[(x,y)]
            if text1[x]==text2[y]:
                dp[(x,y)] = 1+df(x+1,y+1)
            else:
                dp[(x,y)] = max(df(x+1,y),df(x,y+1))
            return dp[(x,y)]
        return df(0,0)
        