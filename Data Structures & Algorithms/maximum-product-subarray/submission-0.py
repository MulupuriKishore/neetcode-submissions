class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ma,mi=1,1
        r=nums[0]
        for x in nums:
            t=x*ma
            ma=max(t,x*mi,x)
            mi=min(t,x*mi,x)
            r=max(r,ma)
        return r
