class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ''
        if t=='':
            return ''
        ct = Counter(t)
        h=0
        n=len(ct)
        re=[-1,-1]
        relen=float('inf')
        wi={}
        x=0
        for y in range(len(s)):
            c=s[y]
            if c in ct:
                wi[c]=1+wi.get(c,0)
            if c in wi and wi[c]==ct[c]:
                h+=1
            while h==n:
                if (y-x+1)<relen:
                    re=[x,y]
                    relen=(y-x+1)
                if s[x] in wi:
                    wi[s[x]]-=1
                if s[x] in ct and wi[s[x]]<ct[s[x]]:
                    h-=1
                x+=1
        x,y=re
        return s[x:y+1] if relen!=float('inf') else ''
        