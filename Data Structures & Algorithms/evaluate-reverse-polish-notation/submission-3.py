class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s=[]
        for x in tokens:
            if x == '+':
                a,b=s.pop(),s.pop()
                r=b+a
                s.append(r)
            elif x=='-':
                a,b=s.pop(),s.pop()
                r=b-a
                s.append(r)
            elif x=='*':
                a,b=s.pop(),s.pop()
                r=b*a
                s.append(r)
            elif x=='/':
                a,b=s.pop(),s.pop()
                r=float(b)/a
                s.append(int(r))
            else:
                s.append(int(x))
        return s[0]       