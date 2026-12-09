class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        cn=Counter(y for x in grid for y in x)
        if not cn[1]:
            return 0
        ro,co=len(grid),len(grid[0])
        ma=0
        v=set()
        def bt(r,c):
            if (r not in range(ro) or c not in range(co) or (r,c) in v or grid[r][c]!=1):
                return 0
            v.add((r,c))
            return (1+bt(r-1,c)+bt(r+1,c)+bt(r,c-1)+bt(r,c+1))
        for r in range(ro):
            for c in range(co):
                if grid[r][c]==1 and (r,c) not in v:
                    ma=max(ma,bt(r,c))
        return ma
        