# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        h=[]
        heapq.heapify(h)
        def t(n):
            if not n:
                return
            heapq.heappush(h,n.val)
            t(n.left)
            t(n.right)
        t(root)
        while k:
            n=heapq.heappop(h)
            k-=1
        return n
        