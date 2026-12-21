class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        sl=nums1+nums2
        sl.sort()
        n=len(sl)
        h=n//2
        if n%2:
            return sl[h]
        else:
            return (sl[h-1]+sl[h])/2
        