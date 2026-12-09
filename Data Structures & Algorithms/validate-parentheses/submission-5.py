class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        s1=[]
        for x in s:
            if x in '({[':
                s1.append(x)
            elif x == ')' and s1 and s1[-1]=='(':
                s1.pop()
                continue
            elif x=='}' and s1 and s1[-1]=='{':
                s1.pop()
                continue
            elif x==']' and s1 and s1[-1]=='[':
                s1.pop()
                continue
            else:
                return False
        if not s1:
            return True
        else:
            return False
                
        