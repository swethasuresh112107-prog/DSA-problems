class Solution(object):
    def maxSubArray(self, nums):
        csum=nums[0]
        max_sum=nums[0]
        for i in range(1,len(nums)):
            csum=max(nums[i],csum+nums[i])
            max_sum=max(max_sum,csum)
        return max_sum
       
        