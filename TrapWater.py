class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        s=[]
        water=0
        for i in range(len(height)):
            while s and height[i]>height[s[-1]]:
                bottom=s.pop()
                if not s:
                    break
                width=i-s[-1]-1
                h=min(height[i],height[s[-1]])-height[bottom]
                water+=h*width
            s.append(i)
        return water
