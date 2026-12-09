class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h=[]
        for a,b in points:
            d=(a**2)+(b**2)
            h.append([d,a,b])
        heapq.heapify(h)
        r=[]
        while k:
            d,a,b=heapq.heappop(h)
            r.append([a,b])
            k-=1
        return r

        