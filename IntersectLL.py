# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type head1, head1: ListNode
        :rtype: ListNode
        """
        s1=set()
        s2=set()
        t1=headA
        t2=headB
        ans=None
        while t1:
            s1.add(t1)
            t1=t1.next
        while t2:
            if t2 in s1:
                ans=t2
                break
            s2.add(t2)
            t2=t2.next
        return ans

