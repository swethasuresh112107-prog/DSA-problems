class Solution(object):
    def sortedSquares(self, nums):
        nums= sorted(nums)
        result=[]
        for i in nums:
          result.append(i*i )
        return sorted(result)