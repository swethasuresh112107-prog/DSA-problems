class Solution(object):
    def sortedSquares(self, nums):
        nums= sorted(nums)
        result=[0]*len(nums)
        i=0
        j=len(nums)-1
        k=len(result)-1
        while i<=j:
          l=nums[i]*nums[i]
          r=nums[j]*nums[j]
          if l>r:
            result[k]=l
            i+=1
          else:
            result[k]=r
            j-=1
          k-=1
        return result

