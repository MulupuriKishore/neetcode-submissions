class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas)<sum(cost):
            return -1
        re=0
        t=0
        for x in range(len(gas)):
            t+=(gas[x]-cost[x])
            if t<0:
                t=0
                re=x+1
        return re
        