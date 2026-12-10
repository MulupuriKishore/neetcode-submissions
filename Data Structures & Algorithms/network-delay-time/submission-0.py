class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        h=defaultdict(list)
        for x,y,z in times:
            h[x].append((y,z))
        v=set()
        mh=[(0,k)]
        re=0
        while mh:
            w1,n1=heapq.heappop(mh)
            if n1 in v:
                continue
            re = max(re,w1)
            v.add(n1)
            for n2,w2 in h[n1]:
                heapq.heappush(mh,[w1+w2,n2])
        return re if len(v) == n else -1

        