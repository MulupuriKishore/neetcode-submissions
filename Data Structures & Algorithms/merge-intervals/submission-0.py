class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        re=[intervals[0]]
        for s,e in intervals[1:]:
            le=re[-1][1]
            if s<=le:
                re[-1][1]=max(le,e)
            else:
                re.append([s,e])
        return re
        