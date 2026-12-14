class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        l = [1]*len(nums)
        for x in range(len(nums)-1,-1,-1):
            for y in range(x+1,len(nums)):
                if nums[x]<nums[y]:
                    l[x] = max(l[x],1+l[y])
        return max(l)
        