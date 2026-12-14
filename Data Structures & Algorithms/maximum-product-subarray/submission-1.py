class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ma,mi=1,1
        r=nums[0]
        for x in nums:
            t=x*ma
            tt=x*mi
            ma=max(t,tt,x)
            mi=min(t,tt,x)
            r=max(r,ma)
        return r
