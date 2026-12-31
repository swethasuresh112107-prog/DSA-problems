class Solution(object):
    def majorityElement(self, nums):
       freq={}
       n=len(nums)
       for num in nums:
        freq[num]=freq.get(num,0)+1
       result=[]
       for key,val in freq.items():
           if val>n//3:
            result.append(key)
       return result 

            