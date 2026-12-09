class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid:
            return None
        cn = Counter(y for x in grid for y in x)
        if not cn[0]:
            return
        ro,co=len(grid),len(grid[0])
        v=set()
        q=deque()
        def bt(r,c):
            if r<0 or c<0 or r>=ro or c>=co or (r,c) in v or grid[r][c]==-1:
                return
            q.append([r,c])
            v.add((r,c))
        for r in range(ro):
            for c in range(co):
                if grid[r][c]==0:
                    v.add((r,c))
                    q.append([r,c])
        d=0
        while q:
            for x in range(len(q)):
                r,c=q.popleft()
                grid[r][c]=d
                bt(r-1,c)
                bt(r+1,c)
                bt(r,c-1)
                bt(r,c+1)
            d+=1
        
        