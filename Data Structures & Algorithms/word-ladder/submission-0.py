class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        ne=defaultdict(list)
        wordList.append(beginWord)
        for w in wordList:
            for x in range(len(w)):
                p=w[:x]+'*'+w[x+1:]
                ne[p].append(w)
        v=set([beginWord])
        q=deque([beginWord])
        re=1
        while q:
            for x in range(len(q)):
                w=q.popleft()
                if w==endWord:
                    return re
                for y in range(len(w)):
                    p=w[:y]+'*'+w[y+1:]
                    for nw in ne[p]:
                        if nw not in v:
                            v.add(nw)
                            q.append(nw)
            re+=1
        return 0
         