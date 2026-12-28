class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        d={}
        nums=[1]+nums+[1]
        def df(l,r):
            if l>r:
                return 0
            if (l,r) in d:
                return d[(l,r)]
            d[(l,r)]=0
            for x in range(l,r+1):
                c=nums[l-1]*nums[x]*nums[r+1]
                c+=df(l,x-1)+df(x+1,r)
                d[(l,r)]=max(d[(l,r)],c)
            return d[(l,r)]
        return df(1,len(nums)-2)

        