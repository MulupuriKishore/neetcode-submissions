class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        d = [[float("inf")]*(len(word2)+1) for _ in range(len(word1)+1)]
        for x in range(len(word2)+1):
            d[len(word1)][x]=len(word2)-x
        for x in range(len(word1)+1):
            d[x][len(word2)]=len(word1)-x
        for x in range(len(word1)-1,-1,-1):
            for y in range(len(word2)-1,-1,-1):
                if word1[x]==word2[y]:
                    d[x][y]=d[x+1][y+1]
                else:
                    d[x][y] = 1+min(d[x+1][y],d[x][y+1],d[x+1][y+1])
        return d[0][0]
        