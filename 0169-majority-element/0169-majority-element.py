class Solution(object):
    def majorityElement(self, nums):
       count=0
       can=None

       for num in nums:
        if count==0:
         can=num
        if can==num:
         count+=1
        else:
            count-=1
       return can


