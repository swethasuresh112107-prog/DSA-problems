class Solution(object):
    def findRotation(self, mat, target):
     n=len(mat)
     for k in range(4):
        if mat==target:
          return True
    
        for i in range(n):
          for j in range(i+1,n):
            mat[i][j], mat[j][i]= mat[j][i],mat[i][j]
        for r in mat:
           r.reverse()
     return False
     
        