class Solution(object):
    def twoSum(self, nums, target):
     s = {}
     for i,n in enumerate(nums):
        diff=target-n
        if diff in s:
            return[i,s[diff]]
        s[n]=i 