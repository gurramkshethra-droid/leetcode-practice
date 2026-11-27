# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self,head:ListNode|None):
        if head is None or head.next is None:
            return head
        temp=self.reverse(head.next)
        head.next.next=head
        head.next=None
        return temp
    def findmid(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        mid=self.findmid(head)
        sec=mid.next
        sec=self.reverse(sec)
        mid.next=None
        cur=head
        first=cur
        while sec is not None:
            t1=first.next
            t2=sec.next
            first.next=sec
            sec.next=t1
            first=t1
            sec=t2
        return cur
