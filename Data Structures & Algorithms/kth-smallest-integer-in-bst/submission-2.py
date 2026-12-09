# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        h=[]
        def t(n):
            if not n:
                return
            t(n.left)
            h.append(n.val)
            t(n.right)
        t(root)
        return h[k-1]
        