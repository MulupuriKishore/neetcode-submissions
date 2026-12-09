# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s,f=head,head.next
        while f and f.next:
            s=s.next
            f=f.next.next
        se = s.next
        s.next=None
        p=None
        while se:
            t=se.next
            se.next=p
            p=se
            se=t
        f=head
        s=p
        while s:
            t1=f.next
            t2=s.next
            f.next=s
            s.next=t1
            f=t1
            s=t2
        