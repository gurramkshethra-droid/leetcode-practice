class Solution(object):
    def minimumCost(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        mod=10**9+7
        res=k
        ans=0
        op=0
        for x in nums:
            if res<x:
                need=(x-res+k-1)//k
                ans+=need*(2*op+need+1)//2
                op+=need
                res+=need*k
            res-=x
        return ans%mod
