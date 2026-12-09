class TrieNode:
    def __init__(self):
        self.c={}
        self.eow = False

class PrefixTree:

    def __init__(self):
        self.r=TrieNode()

    def insert(self, word: str) -> None:
        cu=self.r
        for x in word:
            if x not in cu.c:
                cu.c[x]=TrieNode()
            cu=cu.c[x]
        cu.eow=True
    def search(self, word: str) -> bool:
        cu=self.r
        for x in word:
            if x not in cu.c:
                return False
            cu=cu.c[x]
        return cu.eow

    def startsWith(self, prefix: str) -> bool:
        cu=self.r
        for x in prefix:
            if x not in cu.c:
                return False
            cu=cu.c[x]
        return True