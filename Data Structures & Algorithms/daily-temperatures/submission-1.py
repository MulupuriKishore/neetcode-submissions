class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r=[0]*len(temperatures)
        s=[]
        if len(set(temperatures)) == 1:
            return r
        for x,v in enumerate(temperatures):
            while s and v>s[-1][1]:
                si,sv=s.pop()
                r[si]=x-si
            s.append([x,v])
        return r
        