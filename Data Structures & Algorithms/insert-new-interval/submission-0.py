class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        re=[]
        for x in range(len(intervals)):
            if newInterval[1]<intervals[x][0]:
                re.append(newInterval)
                return re + intervals[x:]
            elif newInterval[0]>intervals[x][1]:
                re.append(intervals[x])
            else:
                newInterval=[min(newInterval[0],intervals[x][0]),max(newInterval[1],intervals[x][1])]
        re.append(newInterval)
        return re
        