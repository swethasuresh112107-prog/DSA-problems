class Solution(object):
    def prefixesDivBy5(self, nums):
        num=0
        result=[]
        for i in nums:
            num=(num*2+i)%5
            if num==0:
                result.append(True)
             
                
             
            else:
                result.append(False)
        return result