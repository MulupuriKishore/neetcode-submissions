class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # candidates = set(candidates)
        # candidates = list(candidates)
        candidates.sort()
        r=[]
        def df(i,c,t):
            if t==target:
                r.append(c[:])
                return
            if t>target or i>=len(candidates):
                return
            c.append(candidates[i])
            df(i+1,c,t+candidates[i])
            c.pop()
            while i+1<len(candidates) and candidates[i]==candidates[i+1]:
                i+=1
            df(i+1,c,t)
        df(0,[],0)
        return r