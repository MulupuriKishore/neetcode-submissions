class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        x,y=0,1
        c=1
        m=1
        while y<len(nums):
            if nums[x]==nums[y]-1:
                y+=1
                x+=1
                c+=1
                if c>m:
                    m=c
            elif nums[x]==nums[y]:
                x+=1
                y+=1
            else:
                x+=1
                y+=1
                c=1
        return m if nums else 0
