class Solution(object):
    def reversePrefix(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        st=s[:k][::-1]+s[k:]
        return st
        
