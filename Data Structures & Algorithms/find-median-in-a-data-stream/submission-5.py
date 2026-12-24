import heapq
class MedianFinder:

    def __init__(self):
        self.sh=[]
        self.mh=[]

    def addNum(self, num: int) -> None:
        heapq.heappush(self.sh,-1*num)
        if (self.sh and self.mh and (-1*self.sh[0])>self.mh[0]):
            v=heapq.heappop(self.sh)*-1
            heapq.heappush(self.mh,v)
        if len(self.sh)==len(self.mh)+2:
            v=heapq.heappop(self.sh)*-1
            heapq.heappush(self.mh,v)
        if len(self.mh)==len(self.sh)+2:
            v=heapq.heappop(self.mh)
            heapq.heappush(self.sh,-v)
    def findMedian(self) -> float:
        if len(self.sh)==len(self.mh)+1:
            return self.sh[0]*-1
        if len(self.mh)==len(self.sh)+1:
            return self.mh[0]
        return ((-1*self.sh[0])+self.mh[0])/2