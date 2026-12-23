# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        re=[]
        def df(r):
            if not r:
                re.append('N')
                return
            re.append(str(r.val))
            df(r.left)
            df(r.right)
        df(root)
        return ','.join(re)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        v = data.split(',')
        self.x=0
        def df():
            if v[self.x]=='N':
                self.x+=1
                return
            n = TreeNode(int(v[self.x]))
            self.x+=1
            n.left=df()
            n.right=df()
            return n
        return df()
