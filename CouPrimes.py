class Solution(object):
    def countPrimes(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n<=2:
            return 0
        a=[1]*n
        a[0]=0
        a[1]=0
        for i in range(2,int(n**0.5)+1):
            if a[i]:
                for j in range(i*i,n,i):
                    a[j]=0
        return sum(a)
