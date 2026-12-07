# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        s=[]
        temp=head
        while temp:
            if temp in s:
                return temp
            s.append(temp)
            temp=temp.next
        return None
