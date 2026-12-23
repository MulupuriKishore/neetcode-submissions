# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        re=[root.val]
        def df(r):
            if not r:
                return 0
            lm=df(r.left)
            rm=df(r.right)
            lm=max(lm,0)
            rm=max(rm,0)
            re[0]=max(re[0],r.val+lm+rm)
            return r.val+max(lm,rm)
        df(root)
        return re[0]
        