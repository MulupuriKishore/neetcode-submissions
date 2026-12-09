class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        r=[]
        def df(i,c,t):
            if t==target:
                r.append(c[:])
                return
            if len(nums)<=i or t>target:
                return
            c.append(nums[i])
            df(i,c,t+nums[i])
            c.pop()
            df(i+1,c,t)
        df(0,[],0)
        return r