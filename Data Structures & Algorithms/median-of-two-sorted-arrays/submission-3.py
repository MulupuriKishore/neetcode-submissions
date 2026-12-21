import statistics
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        for x in nums2:
            nums1.append(x)
        nums1.sort()
        return statistics.median(nums1)