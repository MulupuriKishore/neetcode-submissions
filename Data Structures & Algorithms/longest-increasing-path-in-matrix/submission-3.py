class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ro=len(matrix)
        co=len(matrix[0])
        dp={}
        def df(r,c,pv):
            if (r<0 or c<0 or r==ro or c==co or matrix[r][c]<=pv):
                return 0
            if (r,c) in dp:
                return dp[(r,c)]
            re=1
            re=max(re,1+df(r+1,c,matrix[r][c]))
            re=max(re,1+df(r,c-1,matrix[r][c]))
            re=max(re,1+df(r,c+1,matrix[r][c]))
            re=max(re,1+df(r-1,c,matrix[r][c]))
            dp[(r,c)]=re
            return re
        # mre=1
        for r in range(ro):
            for c in range(co):
                df(r,c,-1)
                # mre=max(mre,df(r,c,-1))

        return max(dp.values())
                
        