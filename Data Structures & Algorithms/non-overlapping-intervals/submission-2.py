class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        re=0
        pe=intervals[0][1]
        for s,e in intervals[1:]:
            if s>=pe:
                pe=e
            else:
                re+=1
                pe=min(pe,e)
        return re
        