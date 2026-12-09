# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        d=ListNode(0)
        c=d
        while list1 and list2:
            if list1.val < list2.val:
                t=ListNode(list1.val)
                c.next=t
                c=c.next
                list1=list1.next
            else:
                t=ListNode(list2.val)
                c.next=t
                c=c.next
                list2=list2.next
        if list1:
            c.next=list1
        if list2:
            c.next=list2
        return d.next
        