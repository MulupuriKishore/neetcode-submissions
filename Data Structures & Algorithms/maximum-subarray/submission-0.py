class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ms=nums[0]
        cs=0
        for x in nums:
            if cs<0:
                cs=0
            cs+=x
            ms=max(ms,cs)
        return ms
        