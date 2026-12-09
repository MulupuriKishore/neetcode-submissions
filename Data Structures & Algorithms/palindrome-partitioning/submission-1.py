class Solution:
    def partition(self, s: str) -> List[List[str]]:
        re=[]
        p=[]
        def ispal(a,i,j):
            while i<j:
                if a[i]!=a[j]:
                    return False
                i+=1
                j-=1
            return True
        def bt(x):
            if x==len(s):
                re.append(p[:])
                return 
            for y in range(x,len(s)):
                if ispal(s,x,y):
                    p.append(s[x:y+1])
                    bt(y+1)
                    p.pop()
        bt(0)
        return re
        