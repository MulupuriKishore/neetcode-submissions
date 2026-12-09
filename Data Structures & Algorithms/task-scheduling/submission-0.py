class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        c = Counter(tasks)
        h = [-x for x in c.values()]
        heapq.heapify(h)
        t=0
        q=deque()
        while h or q:
            t+=1
            if h:
                ct=1+heapq.heappop(h)
                if ct:
                    q.append([ct,t+n])
            if q and q[0][1]==t:
                heapq.heappush(h,q.popleft()[0])
        return t
        