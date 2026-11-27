class Solution(object):
    def rearrangeString(self, s, x, y):
        """
        :type s: str
        :type x: str
        :type y: str
        :rtype: str
        """
        t=""
        xs=""
        ys=""
        for i in range(len(s)):
            if s[i]==y:
                t+=s[i]
            elif s[i]==x:
                xs+=s[i]
            else:
                ys+=s[i]
        return t+ys+xs
        
