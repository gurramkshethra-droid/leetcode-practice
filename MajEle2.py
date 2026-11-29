class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        c={}
        for i in nums:
            if i not in c:
                c[i]=1
            else:
                c[i]+=1
        ans=[]
        for k in c:
            if c[k]>(len(nums)/3):
                ans.append(k)
        return ans
