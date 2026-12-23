class TrieNode:
    def __init__(self):
        self.children={}
        self.isEnd=False
    def addword(self,word):
        cu=self
        for x in word:
            if x not in cu.children:
                cu.children[x]=TrieNode()
            cu=cu.children[x]
        cu.isEnd=True
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root=TrieNode()
        for x in words:
            root.addword(x)
        ro,co=len(board),len(board[0])
        re,v=set(),set()
        def dfs(r,c,n,w):
            if (r<0 or c<0 or r==ro or c==co or (r,c) in v or board[r][c] not in n.children):
                return
            v.add((r,c))
            n=n.children[board[r][c]]
            w+=board[r][c]
            if n.isEnd:
                re.add(w)
            dfs(r+1,c,n,w)
            dfs(r-1,c,n,w)
            dfs(r,c-1,n,w)
            dfs(r,c+1,n,w)
            v.remove((r,c))
        for r in range(ro):
            for c in range(co):
                dfs(r,c,root,'')
        return list(re)