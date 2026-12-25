class Solution(object):
    def modifiedMatrix(self, matrix):
       
        m = len(matrix)
        n = len(matrix[0])

        for j in range(n):
            maxi = 0

            for i in range(m):
                maxi = max(maxi, matrix[i][j])

            for i in range(m):
                if matrix[i][j] == -1:
                    matrix[i][j] = maxi

        return matrix