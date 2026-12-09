"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        d={None:None}
        c=head
        while c:
            c1=Node(c.val)
            d[c]=c1
            c=c.next
        c=head
        while c:
            c1=d[c]
            c1.next=d[c.next]
            c1.random=d[c.random]
            c=c.next
        return d[head]

            
        