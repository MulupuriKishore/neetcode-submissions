class TimeMap:

    def __init__(self):
        self.d={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = []
        self.d[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        re=''
        v=self.d.get(key,[])
        l,r=0,len(v)-1
        while l<=r:
            m = (l+r)//2
            if v[m][1]==timestamp:
                return v[m][0]
            elif v[m][1]>timestamp:
                r=m-1
            else:
                re=v[m][0]
                l=m+1
        return re
