# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        temp=head
        length=1
        if head is None or head.next is None:
            return head
        while temp.next:
            temp=temp.next
            length+=1
        temp.next=head
        k=k%length
        if k==0:
            temp.next=None
            return head
        for i in range(length-k-1):
            head=head.next
        new=head.next
        head.next=None
        return new
