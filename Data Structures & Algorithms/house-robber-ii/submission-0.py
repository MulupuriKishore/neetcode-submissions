class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        def rob1(n):
            r1=0
            r2=0
            for x in n:
                t=max(x+r1,r2)
                r1=r2
                r2=t
            return r2
        return max(rob1(nums[1:]),rob1(nums[:-1]))