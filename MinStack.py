class MinStack(object):

    def __init__(self):
        self.stack=[]
        self.mns=[]

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.stack.append(value)
        if not self.mns:
            self.mns.append(value)
        else:
            self.mns.append(min(value,self.mns[-1]))
        

    def pop(self):
        """
        :rtype: None
        """
        self.stack.pop()
        self.mns.pop()
        

    def top(self):
        """
        :rtype: int
        """
        return self.stack[-1]
        

    def getMin(self):
        """
        :rtype: int
        """
        return self.mns[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
