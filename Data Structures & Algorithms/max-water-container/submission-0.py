class Solution:
    def maxArea(self, heights: List[int]) -> int:
        re=0
        l,r=0,len(heights)-1
        while l<r:
            a=heights[l]
            b=heights[r]
            le=min(a,b)
            aa=(r-l)*le
            re=max(re,aa)
            if a<b:
                l+=1
            else:
                r-=1
        return re
        