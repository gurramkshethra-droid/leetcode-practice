class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        d=-1
        for i in range(len(word)):
            if word[i]==ch:
                d=i
                break
        if d==-1:
            return word
        return word[:d+1][::-1]+word[d+1:]
