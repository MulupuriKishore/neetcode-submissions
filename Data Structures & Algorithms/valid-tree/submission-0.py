class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True
        h={i:[] for i in range(n)}
        v=set()
        for x,y in edges:
            h[x].append(y)
            h[y].append(x)
        def df(x,p):
            if x in v:
                return False
            v.add(x)
            for y in h[x]:
                if y==p:
                    continue
                if not df(y,x):
                    return False
            return True
        return df(0,-1) and n==len(v)