class Solution:
    def checkValidString(self, s: str) -> bool:
        lmin=lmax=0
        for x in s:
            if x=='(':
                lmin+=1
                lmax+=1
            elif x==')':
                lmin-=1
                lmax-=1
            else:
                lmin-=1
                lmax+=1
            if lmax<0:
                return False
            if lmin<0:
                lmin=0
        return lmin==0
        