class Solution(object):
    def maxSubarraySumCircular(self, nums):
       total=sum(nums)
       cmax=nums[0]
       max_sum=nums[0]
       cmin=nums[0]
       min_sum=nums[0]

       for i in range(1,len(nums)):
        cmax=max(nums[i],cmax+nums[i])
        max_sum=max(max_sum,cmax)

        cmin=min(nums[i],cmin+nums[i])
        min_sum=min(min_sum,cmin)
       if max_sum<0:
            return max_sum
       return max(max_sum,total-min_sum)
