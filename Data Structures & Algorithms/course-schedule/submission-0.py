class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        h = {i:[] for i in range(numCourses)}
        v=set()
        for x,y in prerequisites:
            h[x].append(y)
        def df(x):
            if x in v:
                return False
            if h[x]==[]:
                return True
            v.add(x)
            for y in h[x]:
                if not df(y):
                    return False
            v.remove(x)
            h[x]=[]
            return True
        for x in range(numCourses):
            if not df(x):
                return False
        return True
        