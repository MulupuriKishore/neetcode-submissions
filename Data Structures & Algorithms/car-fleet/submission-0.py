class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [[x,y] for x,y in zip(position,speed)]
        s=[]
        for x,y in sorted(cars)[::-1]:
            s.append((target-x)/y)
            if len(s)>=2:
                if s[-1]<=s[-2]:
                    s.pop()
        return len(s)
        