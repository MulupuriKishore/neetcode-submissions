class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for x in nums:
            if x not in d:
                d[x]=1
            else:
                d[x]+=1
        f=[]
        for x in range(len(nums)+1):
            f.append([])
        for x,y in d.items():
            f[y].append(x)
        r=[]
        for x in range(len(f)-1,0,-1):
            for i in f[x]:
                r.append(i)
                if len(r)==k:
                    return r

        
        