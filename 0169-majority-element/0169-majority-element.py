class Solution(object):
    def majorityElement(self, nums):
       freq={}
       for n in nums:
         freq[n]=freq.get(n,0)+1
       for key in freq:
        if freq[key]>len(nums)//2:
          return key

        