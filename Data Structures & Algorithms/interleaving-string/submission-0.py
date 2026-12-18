class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1)+len(s2)!=len(s3):
            return False
        d=[[False]*(len(s2)+1) for _ in range(len(s1)+1)]
        d[len(s1)][len(s2)]=True
        for x in range(len(s1),-1,-1):
            for y in range(len(s2),-1,-1):
                if x < len(s1) and s1[x]==s3[x+y] and d[x+1][y]:
                    d[x][y]=True
                if y<len(s2) and s2[y]==s3[x+y] and d[x][y+1]:
                    d[x][y]=True
        return d[0][0]