class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        c=set()
        pd=set()
        nd=set()

        re=[]
        board= [['.'] * n for _ in range(n)]
        def bt(r):
            if r==n:
                co = [''.join(ro) for ro in board]
                re.append(co)
                return
            for x in range(n):
                if x in c or (r+x) in pd or (r-x) in nd:
                    continue
                c.add(x)
                pd.add(r+x)
                nd.add(r-x)
                board[r][x]='Q'
                bt(r+1)
                c.remove(x)
                pd.remove(r+x)
                nd.remove(r-x)
                board[r][x]='.'
        bt(0)
        return re
        