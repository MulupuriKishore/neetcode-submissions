# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    
    def reverseKGroup(self, head: Optional[ListNode], kt: int) -> Optional[ListNode]:
        d=ListNode(0)
        d.next=head
        gp=d
        while 1:
            k=self.getk(gp,kt)
            if not k:
                break
            gn=k.next
            p,cu=k.next,gp.next
            while cu!=gn:
                t=cu.next
                cu.next=p
                p=cu
                cu=t
            t=gp.next
            gp.next=k
            gp=t
        return d.next
    def getk(self,c,k):
        while c and k:
            c=c.next
            k-=1
        return c