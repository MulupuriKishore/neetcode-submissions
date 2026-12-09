class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        p=set()
        ro=len(board)
        co=len(board[0])
        def bt(r,c,x):
            if x==len(word):
                return True
            if (r<0 or c<0 or r>=ro or c>=co or word[x]!=board[r][c] or (r,c) in p):
                return False
            p.add((r,c))
            re = (bt(r+1, c, x+1) or bt(r-1, c, x+1) or bt(r, c-1, x+1) or bt(r, c+1, x+1))
            p.remove((r,c))
            return re
        for r in range(ro):
            for c in range(co):
                if bt(r,c,0):
                    return True
        return False
        