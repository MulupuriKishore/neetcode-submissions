class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        re=[]
        ss=[]
        def df(x):
            if x==len(nums):
                re.append(ss.copy())
                return
            ss.append(nums[x])
            df(x+1) 

            ss.pop()
            df(x+1)
        df(0)
        return re

        