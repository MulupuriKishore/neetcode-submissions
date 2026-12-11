class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n=len(points)
        d={i:[] for i in range(n)}
        for x in range(n):
            x1,y1=points[x]
            for y in range(x+1,n):
                x2,y2=points[y]
                di=abs(x1-x2)+abs(y1-y2)
                d[x].append([di,y])
                d[y].append([di,x])
        mh=[[0,0]]
        re=0
        v=set()
        while len(v)<n:
            c,x=heapq.heappop(mh)
            if x not in v:
                re+=c
                v.add(x)
                for nc,nx in d[x]:
                    if nx not in v:
                        heapq.heappush(mh,[nc,nx])
        return re
