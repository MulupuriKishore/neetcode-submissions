class CountSquares:

    def __init__(self):
        self.pc=defaultdict(int)
        self.p=[]
    def add(self, point: List[int]) -> None:
        self.pc[tuple(point)]+=1
        self.p.append(point)

    def count(self, point: List[int]) -> int:
        re=0
        px,py=point
        for x,y in self.p:
            if (abs(px-x)!=abs(py-y)) or px==x or py==y:
                continue
            re+=self.pc[(x,py)]*self.pc[(px,y)]
        return re
