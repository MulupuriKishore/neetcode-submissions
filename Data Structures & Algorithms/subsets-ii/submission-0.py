class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        r=[]
        nums.sort()
        def bt(x,s):
            if x==len(nums):
                r.append(s[:])
                return
            s.append(nums[x])
            bt(x+1,s)
            s.pop()
            while x<len(nums)-1 and nums[x]==nums[x+1]:
                x+=1
            bt(x+1,s)
        bt(0,[])
        return r