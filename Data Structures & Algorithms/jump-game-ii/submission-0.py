class Solution:
    def jump(self, nums: List[int]) -> int:
        f=0
        l=r=0
        re=0
        while r<len(nums)-1:
            for x in range(l,r+1):
                f=max(f,x+nums[x])
            l=r+1
            r=f
            re+=1
        return re
        