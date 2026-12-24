class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        ad=defaultdict(list)
        # tickets.sort()
        for s,d in tickets:
            ad[s].append(d)
        for s in ad:
            ad[s].sort(reverse=True)
        re=[]
        def df(s):
            while ad[s]:
                df(ad[s].pop())
            re.append(s)
        df("JFK")
        return re[::-1]
