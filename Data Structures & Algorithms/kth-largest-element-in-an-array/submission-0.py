class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        while len(nums)>=k:
            r=heapq.heappop(nums)
        return r

        