class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        se = {}
        c = 0
        l = 0
        r = 0
        for r in range(len(s)):
            while s[r] in se:
                del se[s[l]]
                l+=1
            se[s[r]]=r
            c = max(c,r-l+1)
            # r+=1
        return c
        