class Solution:
    def rob(self, nums: List[int]) -> int:
        r1=0
        r2=0
        for x in nums:
            t=max(r1+x,r2)
            r1=r2
            r2=t
        return r2
        