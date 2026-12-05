class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=s.strip()
        l=s.split()
        l=l[::-1]
        return " ".join(l)
