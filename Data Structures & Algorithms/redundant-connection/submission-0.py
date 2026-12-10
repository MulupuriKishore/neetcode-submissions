class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n=len(edges)
        p=[i for i in range(n+1)]
        r=[1]*(n+1)
        def find(x):
            if x==p[x]:
                return x
            p[x]=find(p[x])
            return p[x]
        def union(x,y):
            x1,y1=find(x),find(y)
            if x1==y1:
                return False
            if x1>y1:
                p[y1]=x1
                r[x1]+=r[y1]
            else:
                p[x1]=y1
                r[y1]+=r[x1]
            return True
        for x,y in edges:
            if not union(x,y):
                return [x,y]
        