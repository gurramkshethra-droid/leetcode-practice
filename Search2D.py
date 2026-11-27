class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        mm=len(matrix[0])
        n=len(matrix)
        lo=0
        hi=(n*mm)-1
        while lo<=hi:
            mid=(lo+hi)//2
            r=mid//mm
            c=mid%mm
            if matrix[r][c]==target:
               return True
            elif matrix[r][c]<target:
                lo=mid+1
            else:
                hi=mid-1
        return False
        
