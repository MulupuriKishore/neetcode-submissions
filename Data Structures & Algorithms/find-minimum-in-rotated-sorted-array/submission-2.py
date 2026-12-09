class Solution:
    def findMin(self, nums: List[int]) -> int:
        re=nums[0]
        l=0
        r=len(nums)-1
        while l<=r:
            if nums[l]<=nums[r]:
                if re > nums[l]:
                    re = nums[l]
            m = (l+r)//2
            if re > nums[m]:
                re = nums[m]
            if nums[m] >= nums[l]:
                l=m+1
            else:
                r=m-1
        return re
        

        