# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def tree(n,m):
            if not n:
                return 0
            if n.val>=m:
                r=1
            else:
                r=0
            m=max(m,n.val)
            r+=tree(n.left,m)
            r+=tree(n.right,m)
            return r
        return tree(root,-float('inf'))
            
        