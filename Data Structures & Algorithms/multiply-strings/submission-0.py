class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if "0" in [num1,num2]:
            return "0"
        re=[0]*(len(num1)+len(num2))
        num1=num1[::-1]
        num2=num2[::-1]
        for x in range(len(num1)):
            for y in range(len(num2)):
                d = int(num1[x])*int(num2[y])
                re[x+y]+=d
                re[x+y+1]+=(re[x+y]//10)
                re[x+y]=re[x+y]%10
        re,b=re[::-1],0
        while b<len(re) and re[b]==0:
            b+=1
        re=map(str,re[b:])
        return ''.join(re)
        