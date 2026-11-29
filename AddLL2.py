# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        st1=""
        st2=""
        while l1:
            st1+=str(l1.val)
            l1=l1.next
        while l2:
            st2+=str(l2.val)
            l2=l2.next
        k=str(int(st1)+int(st2))
        dummy=ListNode(0)
        cur=dummy
        for i in k:
            cur.next=ListNode(int(i))
            cur=cur.next
        return dummy.next

        
