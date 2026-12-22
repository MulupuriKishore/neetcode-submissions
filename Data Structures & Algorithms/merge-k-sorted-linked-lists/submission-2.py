# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        while len(lists)>1:
            ml=[]
            for x in range(0,len(lists),2):
                l1=lists[x]
                l2=lists[x+1] if x+1<len(lists) else None
                ml.append(self.merge(l1,l2))
            lists=ml
        return lists[0]

    def merge(self,l1,l2):
        d=ListNode(0)
        c=d
        while l1 and l2:
            if l1.val<l2.val:
                c.next=ListNode(l1.val)
                l1=l1.next
            else:
                c.next=ListNode(l2.val)
                l2=l2.next
            c=c.next
        if l1:
            c.next=l1
        if l2:
            c.next=l2
        return d.next