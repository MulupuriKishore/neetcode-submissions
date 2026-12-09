class Solution:
    def reverseBits(self, n: int) -> int:
        r = 0
        for x in range(32):
            b = (n>>x)&1
            r = r | (b << (31-x))
        return r
        