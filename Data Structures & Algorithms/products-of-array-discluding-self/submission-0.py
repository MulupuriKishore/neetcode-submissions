class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        r = [1]*len(nums)
        p = 1
        for x in range(len(nums)):
            r[x] = p
            p = p*nums[x]
        s=1
        for x in range(len(nums)-1,-1,-1):
            r[x]=r[x]*s
            s=s*nums[x]
        return r
        