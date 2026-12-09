class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        re = []
        nums.sort()
        for x in range(len(nums)):
            a=nums[x]
            if x>0 and a == nums[x-1]:
                continue
            l,r = x+1,len(nums)-1
            while l<r:
                b=nums[l]
                c=nums[r]
                t = a+b+c
                if t>0:
                    r-=1
                elif t<0:
                    l+=1
                else:
                    re.append([a,b,c])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1
        return re