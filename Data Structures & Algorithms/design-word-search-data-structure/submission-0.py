class TrieNode:
    def __init__(self):
        self.c={}
        self.eow=False

class WordDictionary:

    def __init__(self):
        self.r=TrieNode()

    def addWord(self, word: str) -> None:
        cu = self.r
        for x in word:
            if x not in cu.c:
                cu.c[x] = TrieNode()
            cu = cu.c[x]
        cu.eow = True

    def search(self, word: str) -> bool:
        def dfs(y,root):
            cu = root
            for x in range(y,len(word)):
                ch = word[x]
                if ch==".":
                    for cc in cu.c.values():
                        if dfs(x+1,cc):
                            return True
                    return False
                else:
                    if ch not in cu.c:
                        return False
                    cu = cu.c[ch]
            return cu.eow
        return dfs(0,self.r)
