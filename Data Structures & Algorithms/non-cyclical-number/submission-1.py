class Solution:
    def isHappy(self, n: int) -> bool:
        s =set()
        while n not in s:
            s.add(n)
            n = self.square(n)
            if n==1:
                return True
        return False
    def square(self,n:int) -> int:
        a=0
        while n:
            d =n%10
            d**=2
            a=a+d
            n//=10
        return a

        