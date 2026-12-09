class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = defaultdict(set)
        c = defaultdict(set)
        s = defaultdict(set)
        for x in range(9):
            for y in range(9):
                if board[x][y]=='.':
                    continue
                if board[x][y] in r[x] or board[x][y] in c[y] or board[x][y] in s[x//3,y//3]:
                    return False
                r[x].add(board[x][y])
                c[y].add(board[x][y])
                s[x//3,y//3].add(board[x][y])
        return True
        