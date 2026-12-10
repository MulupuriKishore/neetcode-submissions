class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        h={i:[] for i in range(numCourses)}
        for x,y in prerequisites:
            h[x].append(y)
        c=set()
        v=set()
        re=[]
        def df(x):
            if x in c:
                return False
            if x in v:
                return True
            c.add(x)
            for y in h[x]:
                if not df(y):
                    return False
            c.remove(x)
            v.add(x)
            re.append(x)
            return True
        for x in range(numCourses):
            if not df(x):
                return []
        return re