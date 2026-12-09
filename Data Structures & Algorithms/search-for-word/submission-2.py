class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # p=set()
        ro=len(board)
        co=len(board[0])
        bc=Counter(ch for row in board for ch in row)
        wc=Counter(word)
        for ch,cn in wc.items():
            if bc[ch]<cn:
                return False
        def bt(r,c,x):
            if x==len(word):
                return True
            if (r<0 or c<0 or r>=ro or c>=co or word[x]!=board[r][c]):
                return False
            # p.add((r,c))
            t=board[r][c]
            board[r][c]='&'
            re = (bt(r+1, c, x+1) or bt(r-1, c, x+1) or bt(r, c-1, x+1) or bt(r, c+1, x+1))
            # p.remove((r,c))
            board[r][c]=t
            return re
        for r in range(ro):
            for c in range(co):
                if bt(r,c,0):
                    return True
        return False
        