class Solution(object):
    def minSubArrayLen(self, target, nums):
       l=0
       r=0
       minimum=[]
       sum=0
       while r <len(nums):
          sum+=nums[r]
          while sum>=target:
            minimum.append(r-l+1)
            sum -= nums[l]
            l+=1
          r +=1
       return 0 if len(minimum)==0 else min(minimum)