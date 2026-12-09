class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        l=0
        for x in nums:
            if x-1 not in nums:
                ll=1
                while x+ll in nums:
                    ll+=1
                l=max(l,ll)

        return l
