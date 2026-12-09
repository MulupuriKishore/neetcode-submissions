"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x : x.start)
        for x in range(len(intervals)):
            if x==0:
                a = intervals[x].end
            else:
                if intervals[x].start<a:
                    return False
                a = intervals[x].end 
        return True

