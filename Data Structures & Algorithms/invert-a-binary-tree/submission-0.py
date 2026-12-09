# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        c=root
        if c:
            c.left,c.right=c.right,c.left
            self.invertTree(c.left)
            self.invertTree(c.right)
        return root
        