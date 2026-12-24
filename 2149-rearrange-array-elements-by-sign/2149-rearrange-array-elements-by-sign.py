class Solution(object):
    def rearrangeArray(self, nums):
       pos=[]
       neg=[]
            
       for i in nums:
        if i>0:
            pos.append(i)
        else:
            neg.append(i)
       result=[]
       for i in range( len(pos)):
         result.append(pos[i])
         result.append(neg[i])
       return result


        