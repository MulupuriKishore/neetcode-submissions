class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        li={}

        for x,y in enumerate(s):
            li[y]=x
        re=[]
        si=e=0
        for x,y in enumerate(s):
            si+=1
            e=max(e,li[y])
            if x==e:
                re.append(si)
                si=0
        return re

        