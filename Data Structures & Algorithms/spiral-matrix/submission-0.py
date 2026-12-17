class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        re=[]
        l,r=0,len(matrix[0])
        t,b=0,len(matrix)

        while l<r and t<b:
            for x in range(l,r):
                re.append(matrix[t][x])
            t+=1
            for x in range(t,b):
                re.append(matrix[x][r-1])
            r-=1
            if not (l<r and t<b):
                break
            for x in range(r-1,l-1,-1):
                re.append(matrix[b-1][x])
            b-=1
            for x in range(b-1,t-1,-1):
                re.append(matrix[x][l])
            l+=1
        return re