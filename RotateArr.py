class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        ans=[]
        k=k%n
        steps=n-k
        p=0
        while steps<n:
            ans.append(nums[steps])
            steps+=1
        while p<n-k:
            ans.append(nums[p])
            p+=1
        nums[:]=ans
        return numsRotate
