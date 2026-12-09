# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        d=ListNode(0)
        c=d
        ca=0
        while l1 or l2:
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0
            s=v1+v2+ca
            n=s%10
            ca=s//10
            c.next=ListNode(n)
            c=c.next
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
        if ca:
            c.next=ListNode(ca)
        return d.next