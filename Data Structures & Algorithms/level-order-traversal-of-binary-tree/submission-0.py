# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q=collections.deque()
        r=[]
        q.append(root)
        while q:
            l=[]
            ql=len(q)
            for _ in range(ql):
                n=q.popleft()
                if n:
                    l.append(n.val)
                    q.append(n.left)
                    q.append(n.right)
            if l:
                r.append(l)
        return r
            
        