class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ro,co=len(heights),len(heights[0])
        p=set()
        a=set()
        def df(r,c,v,ph):
            if(r<0 or r>=ro or c<0 or c>=co or (r,c) in v or heights[r][c]<ph):
                return
            v.add((r,c))
            df(r-1,c,v,heights[r][c])
            df(r+1,c,v,heights[r][c])
            df(r,c-1,v,heights[r][c])
            df(r,c+1,v,heights[r][c])
        for c in range(co):
            df(0,c,p,heights[0][c])
            df(ro-1,c,a,heights[ro-1][c])
        for r in range(ro):
            df(r,0,p,heights[r][0])
            df(r,co-1,a,heights[r][co-1])
        re=[]
        for r in range(ro):
            for c in range(co):
                if (r,c) in p and (r,c) in a:
                    re.append([r,c])
        return re