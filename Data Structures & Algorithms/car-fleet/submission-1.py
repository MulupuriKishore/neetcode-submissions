class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position,speed),reverse=True)
        s=[]
        for x,y in cars:
            s.append((target-x)/y)
            if len(s)>=2:
                if s[-1]<=s[-2]:
                    s.pop()
        return len(s)
        