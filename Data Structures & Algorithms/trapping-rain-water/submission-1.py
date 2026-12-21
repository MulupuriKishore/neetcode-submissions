class Solution:
    def trap(self, height: List[int]) -> int:
        pm=[]
        pm.append(height[0])
        for x in range(1,len(height)):
            # if pm[x-1]>height[x]:
            #     pm.append(pm[x-1])
            # else:
            #     pm.append(height[x])
            pm.append(max(pm[x-1],height[x]))
        sm=[0]*len(height)
        sm[-1]=height[-1]
        for x in range(len(height)-2,-1,-1):
            # if sm[x+1]>height[x]:
            #     sm[x]=sm[x+1]
            # else:
            #     sm[x]=height[x]
            sm[x]=max(sm[x+1],height[x])
        re=0
        for x in range(len(height)):
            re+=min(pm[x],sm[x])-height[x]
        return re