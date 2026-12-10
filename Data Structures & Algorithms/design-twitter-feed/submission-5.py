class Twitter:

    def __init__(self):
        self.c=0
        self.fo=defaultdict(set)
        self.po=defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.po[userId].append([self.c,tweetId])
        self.c-=1

    def getNewsFeed(self, userId: int) -> List[int]:
        re=[]
        h=[]
        self.fo[userId].add(userId)
        for feeId in self.fo[userId]:
            if feeId in self.po:
                i=len(self.po[feeId])-1
                c,t=self.po[feeId][i]
                h.append([c,t,feeId,i-1])
        heapq.heapify(h)
        while h and len(re)<10:
            c,t,feeId,i=heapq.heappop(h)
            re.append(t)
            if i>=0:
                c,t=self.po[feeId][i]
                heapq.heappush(h,[c,t,feeId,i-1])
        return re

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId!=followeeId:
            self.fo[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.fo[followerId]:
            self.fo[followerId].remove(followeeId)
