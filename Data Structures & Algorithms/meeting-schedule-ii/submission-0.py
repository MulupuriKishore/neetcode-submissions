"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        st = sorted([x.start for x in intervals])
        en = sorted([x.end for x in intervals])
        r=c=0
        s=e=0
        while s<len(st):
            if st[s]<en[e]:
                s+=1
                c+=1
            else:
                e+=1
                c-=1
            r=max(r,c)
        return r