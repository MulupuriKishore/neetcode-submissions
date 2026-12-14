class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n=sum(nums)
        if n%2:
            return False
        d=set()
        t=n//2
        d.add(0)
        for x in range(len(nums)-1,-1,-1):
            td=d.copy()
            for y in d:
                if nums[x]+y==t:
                    return True
                td.add(nums[x]+y)
                # td.add(y)
            d=td
        return False
        