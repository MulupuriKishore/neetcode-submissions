class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l=0
        if len(s2)<len(s1):
            return False
        d1=[0]*26
        d2=[0]*26
        for x in range(len(s1)):
            d1[ord(s1[x])-ord('a')]+=1
            d2[ord(s2[x])-ord('a')]+=1
        m=0
        for x in range(26):
            if d1[x]==d2[x]:
                m+=1
        r = len(s1)
        for r in range(len(s1),len(s2)):
            if m==26:
                return True
            i = ord(s2[r]) - ord('a')
            d2[i]+=1
            if d2[i]==d1[i]:
                m+=1
            elif d1[i]+1 == d2[i]:
                m-=1
            i = ord(s2[l]) - ord('a')
            d2[i]-=1
            if d2[i]==d1[i]:
                m+=1
            elif d1[i]-1 == d2[i]:
                m-=1
            l+=1
            # r+=1
        return m==26
        
        
            


        