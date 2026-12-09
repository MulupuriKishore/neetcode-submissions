class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        l=0
        m=0
        re=0
        for x in range(len(s)):
            if s[x] in d:
                d[s[x]]+=1
            else:
                d[s[x]]=1
            m=max(m,d[s[x]])
            while (x-l+1) - m > k:
                d[s[l]]-=1
                l+=1
            re = max(re,x-l+1)
        return re
        