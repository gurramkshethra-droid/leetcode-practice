class Solution(object):
    def maximumValue(self, n, s, m):
        """
        :type n: int
        :type s: int
        :type m: int
        :rtype: int
        """
        if n==1:
            return s
        k=n//2
        return s+k*m-(k-1)
        
