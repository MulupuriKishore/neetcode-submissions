class Solution:
    def myPow(self, x: float, n: int) -> float:
        def p(x,n):
            if x==0:
                return 0
            if n==0:
                return 1
            re=p(x*x,n//2)
            # re=re*re
            return x*re if n%2 else re
        re=p(x,abs(n))
        return re if n>=0 else 1/re
        