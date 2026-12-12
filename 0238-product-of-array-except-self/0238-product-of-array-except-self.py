class Solution(object):
    def productExceptSelf(self, nums):
       final=[1]*len(nums)
       pre=1
       for i in range(len(nums)):
         final[i]=pre
         pre=pre*nums[i]
       suff=1
       for i in range(len(nums)-1,-1,-1):
        final[i]=final[i]*suff
        suff=suff*nums[i]
       return final