class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False]*(len(s)+1)
        dp[len(s)]=True
        for x in range(len(s)-1,-1,-1):
            for y in wordDict:
                if x+len(y)<=len(s) and y==s[x:x+len(y)]:
                    dp[x]=dp[x+len(y)]
                if dp[x]:
                    break
        return dp[0]
