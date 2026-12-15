class Solution:
    def reverse(self, x: int) -> int:
        s = -1 if x<0 else 1
        x = abs(x)
        r = 0
        while x >0:
            d = x%10
            r = r * 10 + d
            x = x//10
        r = r* s
        if r < -2**31 or r > 2**31 - 1:
            return 0
        return r