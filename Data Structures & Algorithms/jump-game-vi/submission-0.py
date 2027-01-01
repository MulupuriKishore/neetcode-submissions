class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        dp=[0]*len(nums)
        dp[0]=nums[0]
        mq=deque()
        mq.append(0)
        for x in range(1,len(nums)):
            while mq and mq[0]<x-k:
                mq.popleft()
            dp[x]=nums[x]+dp[mq[0]]
            while mq and dp[mq[-1]]<=dp[x]:
                mq.pop()
            mq.append(x)
        return dp[len(nums)-1]
