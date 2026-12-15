class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        d={}
        def bt(x,cs):
            if (x,cs) in d:
                return d[(x,cs)]
            if x==len(nums):
                return 1 if cs==target else 0
            d[(x,cs)]=(bt(x+1,cs+nums[x])+bt(x+1,cs-nums[x]))
            return d[(x,cs)]
        return bt(0,0)
        