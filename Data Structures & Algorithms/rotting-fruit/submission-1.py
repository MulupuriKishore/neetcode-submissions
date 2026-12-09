class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        ro,co=len(grid),len(grid[0])
        q=deque()
        f=0
        t=0
        for r in range(ro):
            for c in range(co):
                if grid[r][c]==1:
                    f+=1
                elif grid[r][c]==2:
                    q.append([r,c])
        d=[[1,0],[-1,0],[0,1],[0,-1]]
        while q and f:
            for x in range(len(q)):
                r,c=q.popleft()
                for dr,dc in d:
                    r1,c1=dr+r,dc+c
                    if (r1<0 or r1>=ro or c1<0 or c1>=co or grid[r1][c1]!=1):
                        continue
                    grid[r1][c1]=2
                    q.append([r1,c1])
                    f-=1
            t+=1
        return t if not f else -1
        