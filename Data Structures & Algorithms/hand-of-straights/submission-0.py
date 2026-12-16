class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize:
            return False
        c={}
        for x in hand:
            if x in c:
                c[x]+=1
            else:
                c[x]=1
        mh=list(c.keys())
        heapq.heapify(mh)
        while mh:
            l=mh[0]
            for x in range(l,l+groupSize):
                if x not in c:
                    return False
                c[x]-=1
                if c[x]==0:
                    if mh[0]!=x:
                        return False
                    heapq.heappop(mh)   
        return True
        