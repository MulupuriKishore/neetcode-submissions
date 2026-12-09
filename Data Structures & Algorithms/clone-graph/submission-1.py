"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        h={}
        def df(n):
            if n in h:
                return h[n]
            if n:
                c = Node(n.val)
                h[n]=c
                for x in n.neighbors:
                    c.neighbors.append(df(x))
                return c
        return df(node)
        