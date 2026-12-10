class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ro,co = len(board),len(board[0])
        def df(r,c):
            if r<0 or r>=ro or c<0 or c>=co or board[r][c]!='O':
                return 
            board[r][c]="T"
            df(r-1,c)
            df(r+1,c)
            df(r,c-1)
            df(r,c+1)
        for r in range(ro):
            for c in range(co):
                if board[r][c]=='O' and (r==0 or r==ro-1) or (c==0 or c==co-1):
                    df(r,c)
        for r in range(ro):
            for c in range(co):
                if board[r][c]=='O':
                    board[r][c]='X'
                elif board[r][c]=='T':
                    board[r][c]='O'        