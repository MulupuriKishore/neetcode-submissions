class Solution:
    def maxArea(self, heights: List[int]) -> int:
        re=0
        l,r=0,len(heights)-1
        while l<r:
            # a=heights[l]
            # b=heights[r]
            le=min(heights[l],heights[r])
            aa=(r-l)*min(heights[l],heights[r])
            re=max(re,aa)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return re
        