class Solution:
    def numDecodings(self, s: str) -> int:
        dp = {len(s):1}
        def df(x):
            if x in dp:
                return dp[x]
            if s[x]=='0':
                return 0
            re = df(x+1)
            if (x+1<len(s) and (s[x]=='1' or s[x]=='2' and s[x+1] in '0123456')):
                re+=df(x+2)
            dp[x]=re
            return re
        return df(0)
        