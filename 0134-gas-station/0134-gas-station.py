class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        if sum(gas)<sum(cost):
            return -1
        start=0
        tank=0
        for i in range(len(gas)):
            amount=gas[i]-cost[i]
            tank+=amount
            if tank<0:
              start=i+1
              tank=0
        return start