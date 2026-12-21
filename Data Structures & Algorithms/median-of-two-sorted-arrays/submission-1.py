class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        l=nums1+nums2
        sl=sorted(l)
        n=len(sl)
        h=n//2
        if n%2:
            return sl[h]
        else:
            return (sl[h-1]+sl[h])/2
        