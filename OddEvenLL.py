# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        temp=head
        even=ListNode(0)
        t1=even
        odd=ListNode(0)
        t2=odd
        i=1
        while temp:
            if i%2==0:
                even.next=temp
                even=even.next
            else:
                odd.next=temp
                odd=odd.next
            temp=temp.next
            i+=1
        odd.next=t1.next
        even.next=None
        return t2.next
