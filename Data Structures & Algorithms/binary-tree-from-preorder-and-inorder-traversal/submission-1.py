# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        h={}
        for i,v in enumerate(inorder):
            h[v]=i
        p=0
        def dfs(x,y):
            if x>y:
                return None
            nonlocal p
            r = TreeNode(preorder[p])
            m=h[preorder[p]]
            p+=1
            r.left = dfs(x,m-1)
            r.right=dfs(m+1,y)
            return r
        return dfs(0,len(preorder)-1)
        