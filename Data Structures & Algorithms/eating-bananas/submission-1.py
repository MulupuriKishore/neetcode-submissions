class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = math.ceil(sum(piles)/h)
        r = math.ceil(sum(piles)/(h-len(piles)+1))
        re=r
        while l<=r:
            m=(l+r)//2
            h1=0
            for x in piles:
                h1+=math.ceil(x/m)
            if h1<=h:
                re=min(re,m)
                r=m-1
            else:
                l=m+1
        return re
        