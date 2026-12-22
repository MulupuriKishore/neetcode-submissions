# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        h=[]

        for x in lists:
            c=x
            while c:
                heapq.heappush(h,c.val)
                c=c.next
        d=ListNode(0)
        c=d
        while h:
            cv=heapq.heappop(h)
            c.next=ListNode(cv)
            c=c.next
        return d.next
        