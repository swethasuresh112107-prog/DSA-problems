class Solution(object):
    def trap(self, height):
       n=len(height)
       left_max=[0]*n
       right_max=[0]*n
       left=0
       right=0
       for i in range(n):
        left=max(left,height[i])
        left_max[i]=left
       for i in range(n-1,-1,-1):
         right=max(right,height[i])
         right_max[i]=right
       
       total=0

       for i in range(n):
        water=min(left_max[i],right_max[i])-height[i]
        total+=water
       return total


    