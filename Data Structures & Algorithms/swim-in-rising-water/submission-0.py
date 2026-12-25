class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n=len(grid)
        v=set()
        mh=[[grid[0][0],0,0]]
        v.add((0,0))
        d=[[0,1],[0,-1],[1,0],[-1,0]]
        while mh:
            h,r,c=heapq.heappop(mh)
            if r==n-1 and c==n-1:
                return h
            for dr,dc in d:
                nr=r+dr
                nc=c+dc
                if (nr<0 or nc<0 or nr==n or nc==n or (nr,nc) in v):
                    continue
                v.add((nr,nc))
                heapq.heappush(mh,[max(h,grid[nr][nc]),nr,nc])