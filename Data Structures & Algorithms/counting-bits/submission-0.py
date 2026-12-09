class Solution:
    def countBits(self, n: int) -> List[int]:
        r=[]
        for x in range(n+1):
            c = 0
            while x:
                x&=x-1
                c+=1
            r.append(c)
        return r

        