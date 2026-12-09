class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        s=[]
        r=[]
        def bt(o,c):
            if o==c==n:
                r.append("".join(s))
                return
            if o<n:
                s.append("(")
                bt(o+1,c)
                s.pop()
            if c<o:
                s.append(")")
                bt(o,c+1)
                s.pop()
        bt(0,0)
        return r
        