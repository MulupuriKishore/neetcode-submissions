class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        se = set()
        c = 0
        l = 0
        r = 0
        while r<len(s):
            while s[r] in se:
                se.remove(s[l])
                l+=1
            se.add(s[r])
            c = max(c,len(se))
            r+=1
        return c
        