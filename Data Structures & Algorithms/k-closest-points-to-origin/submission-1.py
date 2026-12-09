class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h=[]
        heapq.heapify(h)
        for a,b in points:
            d=-((a**2)+(b**2))
            heapq.heappush(h,[d,a,b])
            if len(h)>k:
                heapq.heappop(h)
        
        r=[]
        while h:
            d,a,b=heapq.heappop(h)
            r.append([a,b])
            # k-=1
        return r

        