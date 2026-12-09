class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        s=[]
        for x in tokens:
            if x in ["+","-","*","/"]:
                a=s.pop()
                b=s.pop()
                if x=='+':
                    r=a+b
                elif x=='-':
                    r=b-a
                elif x=='*':
                    r=a*b
                elif x=='/':
                    r=float(b)/a
                s.append(int(r))
            else:
                s.append(int(x))
        return s[0]
        