class Solution(object):
    def shortestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        rev=s[::-1]
        for i in range(len(s)):
            if s.startswith(rev[i:]):
                return rev[:i]+s
        return ""
        
