# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q=deque([root])
        # q.append(root)
        re=[]
        while q:
            r=None
            ql=len(q)
            for _ in range(ql):
                n=q.popleft()
                if n:
                    r=n.val
                    if n.left:
                        q.append(n.left)
                    if n.right:
                        q.append(n.right)
            re.append(r)
        return re
        