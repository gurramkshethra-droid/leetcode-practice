class Solution(object):
    def reverseOnlyLetters(self, s):
        """
        :type s: str
        :rtype: str
        """
        k=""
        st=[i for i in s if i.isalpha()][::-1]
        p1=0
        for i in s:
            if i.isalpha():
                k+=st[p1]
                p1+=1
            else:
                k+=i
        return k

