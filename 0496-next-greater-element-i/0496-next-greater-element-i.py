class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
       stack=[]
       dic={}
       
       for i in nums2:
         while stack and i>stack[-1]:
            top=stack.pop()
            dic[top]=i
         stack.append(i)

       for i in stack:
         dic[i]=-1
       result=[]
       for i in nums1:
         result.append(dic[i])
       return result