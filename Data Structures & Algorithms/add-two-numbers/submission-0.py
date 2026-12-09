# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        du=ListNode(0)
        cu=du
        ca=0
        while l1 or l2 or ca:
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0
            d=v1+v2+ca
            ca=d//10
            d=d%10
            cu.next=ListNode(d)
            cu=cu.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return du.next
        