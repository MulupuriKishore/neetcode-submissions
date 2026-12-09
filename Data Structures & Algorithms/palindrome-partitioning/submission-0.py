class Solution:
    def partition(self, s: str) -> List[List[str]]:
        re=[]
        p=[]
        def bt(x):
            if x==len(s):
                re.append(p[:])
                return 
            for y in range(x,len(s)):
                if s[x:y+1]==s[x:y+1][::-1]:
                    p.append(s[x:y+1])
                    bt(y+1)
                    p.pop()
        bt(0)
        return re
        