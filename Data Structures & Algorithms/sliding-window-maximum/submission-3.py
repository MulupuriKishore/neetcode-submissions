class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        re=deque()
        x=0
        y=0
        o=[]
        while y<len(nums):
            while re and nums[re[-1]]<nums[y]:
                re.pop()
            re.append(y)
            if x>re[0]:
                re.popleft()
            if y+1>=k:
                o.append(nums[re[0]])
                x+=1
            y+=1
        return o
        