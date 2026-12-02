class Solution(object):
    def completePrime(self, num):
        """
        :type num: int
        :rtype: bool
        """
        def isPrime(n):
            if n<2:
                return False
            for i in range(2,int(n**0.5)+1):
                if n%i==0:
                    return False
            return True
        s=str(num)
        for i in range(1,len(s)+1):
            prefix=int(s[:i])
            suffix=int(s[i-1:])
            if not isPrime(prefix) or not isPrime(suffix):
                return False
        return True
