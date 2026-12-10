class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        p=[i for i in range(n)]
        r=[1]*n
        def find(x):
            re=x
            while re!=p[re]:
                p[re]=p[p[re]]
                re=find(p[re])
            return re
        def union(x,y):
            x1,y1=find(x),find(y)
            if x1==y1:
                return 0
            if r[x1]>r[y1]:
                p[y1]=x1
                r[x1]+=r[y1]
            else:
                p[x1]=y1
                r[y1]+=r[x1]
            return 1
        res=n
        for x,y in edges:
            res-=union(x,y)
        return res

        