class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        for x in range(len(nums)):
            nums[x]=-nums[x]
        heapq.heapify(nums)
        while k:
            r=heapq.heappop(nums)
            k-=1
        return -r

        