# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        b=True
        def bt(c):
            nonlocal b
            if c is None:
                return 0
            l = bt(c.left)
            r = bt(c.right)
            if abs(l-r)>1:
                b=False
                return 0
            return 1 + max(l,r)
        bt(root)
        return b
        