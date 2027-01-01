class Solution(object):
    def findErrorNums(self, nums):
        res=[0,0]
        count=Counter(nums)
        for num in range(1,len(nums)+1):
            if count[num]==0:
                res[1]=num
            if count[num]==2:
                res[0]=num
        return res 