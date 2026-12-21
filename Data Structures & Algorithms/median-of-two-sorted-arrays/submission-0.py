class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a,b=nums1,nums2
        if len(b)<len(a):
            a,b=b,a
        l=0
        r=len(a)-1
        t=len(a)+len(b)
        h=t//2
        while 1:
            x=(l+r)//2
            y=h-x-2
            al=a[x] if x>=0 else float('-inf')
            ar=a[x+1] if x+1<len(a) else float('inf')
            bl=b[y] if y>=0 else float('-inf')
            br=b[y+1] if y+1<len(b) else float('inf')

            if al<=br and bl<=ar:
                if t%2:
                    return min(ar,br)
                else:
                    return (max(al,bl)+min(ar,br))/2
            elif al>br:
                r=x-1
            else:
                l=x+1
        