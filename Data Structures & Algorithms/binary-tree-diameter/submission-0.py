# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        re=0
        def m(root):
            nonlocal re
            if root is None:
                return 0
            l = m(root.left)
            r = m(root.right)
            re = max(re,l+r)
            return 1 + max(l,r)
        m(root)
        return re
        
        