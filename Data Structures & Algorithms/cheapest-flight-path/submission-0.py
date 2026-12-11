class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        co=[float("inf")]*n
        co[src]=0
        for x in range(k+1):
            tco=co.copy()
            for s,d,c in flights:
                if co[s]!=float("inf"):
                    if co[s]+c<tco[d]:
                        tco[d] = co[s]+c
            co=tco
        if co[dst]==float("inf"):
            return -1
        else:
            return co[dst]