# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        re=[]
        c=head
        cc=0
        r=[]
        while c:
            r.append(c.val)
            cc+=1
            if cc==k:
                re.extend(r[::-1])
                cc=0
                r=[]
            c=c.next
        if r and len(r)<k:
            re.extend(r)
        d=ListNode(0)
        c=d
        for x in re:
            c.next=ListNode(x)
            c=c.next
        return d.next
        