class Solution:
    def canJump(self, nums: List[int]) -> bool:
        g=len(nums)-1
        for x in range(len(nums)-1,-1,-1):
            if x+nums[x]>=g:
                g=x
        return True if g==0 else False
        