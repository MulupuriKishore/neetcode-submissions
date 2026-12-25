class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        ad={c:set() for w in words for c in w}
        for x in range(len(words)-1):
            w1=words[x]
            w2=words[x+1]
            ml=min(len(w1),len(w2))
            if len(w1)>len(w2) and w1[:ml]==w2[:ml]:
                return ''
            for y in range(ml):
                if w1[y]!=w2[y]:
                    ad[w1[y]].add(w2[y])
                    break
        v={} #false:visited true:current path
        re=[]
        def df(c):
            if c in v:
                return v[c]
            v[c]=True
            for ne in ad[c]:
                if df(ne):
                    return True
            v[c]=False
            re.append(c)
        for c in ad:
            if df(c):
                return ''
        return ''.join(re[::-1])