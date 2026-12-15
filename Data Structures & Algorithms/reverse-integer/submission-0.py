class Solution:
    def reverse(self, x: int) -> int:
        ma=2147483647
        mi=-2147483648
        re=0
        while x:
            d = int(math.fmod(x,10))
            x = int(x/10)
            if (re>ma//10) or (re==ma//10 and d>=ma%10):
                return 0
            if (re<mi//10) or (re==mi//10 and d<=mi%10):
                return 0
            re = (re*10)+d
        return re
        