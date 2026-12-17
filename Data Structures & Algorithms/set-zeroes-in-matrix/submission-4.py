class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rz=False
        r,c=len(matrix),len(matrix[0])
        for x in range(r):
            for y in range(c):
                if matrix[x][y]==0:
                    matrix[0][y]=0
                    if x>0:
                        matrix[x][0]=0
                    else:
                        rz=True
        
        for x in range(1,r):
            for y in range(1,c):
                if matrix[0][y]==0 or matrix[x][0]==0:
                    matrix[x][y]=0
        if matrix[0][0]==0:
            for x in range(r):
                matrix[x][0]=0
        if rz:
            for y in range(c):
                matrix[0][y]=0
        