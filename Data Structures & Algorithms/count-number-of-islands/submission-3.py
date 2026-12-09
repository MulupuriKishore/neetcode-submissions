class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        ro , co = len(grid) , len(grid[0])
        # cn = Counter(y for x in grid for y in x)
        # if not cn["1"]:
        #     return 0
        v=set()
        # q=deque()
        il=0
        # def bfs(r,c):
        #     v.add((r,c))
        #     d=[[1,0],[-1,0],[0,1],[0,-1]]
        #     q.append((r,c))
        #     while q:
        #         row,col=q.popleft()
        #         for rd,rc in d:
        #             r,c=row+rd,col+rc
        #             if (r in range(ro) and
        #                 c in range(co) and 
        #                 grid[r][c] == "1" and
        #                 (r,c) not in v):
        #                     q.append((r,c))
                            # v.add((r,c))
        def dfs(r,c):
            if (r not in range(ro) or
                c not in range(co) or
                grid[r][c] != "1" or
                (r,c) in v):
                return
            v.add((r,c))
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for r in range(ro):
            for c in range(co):
                if grid[r][c]=="1" and (r,c) not in v:
                    dfs(r,c)
                    il+=1
        return il

        