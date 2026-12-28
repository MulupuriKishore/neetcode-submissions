class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        mh=[]
        d={}
        x=0
        intervals.sort()
        for q in sorted(queries):
            while x<len(intervals) and intervals[x][0]<=q:
                l,r=intervals[x]
                heapq.heappush(mh,(r-l+1,r))
                x+=1
            while mh and mh[0][1]<q:
                heapq.heappop(mh)
            d[q] = mh[0][0] if mh else -1
        return [d[x] for x in queries]