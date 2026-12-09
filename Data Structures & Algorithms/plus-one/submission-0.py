class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        d = ''
        for x in digits:
            d += str(x)
        d = int(d)
        d+=1
        d=str(d)
        r=[]
        for x in d:
            r.append(int(x))
        return r