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
    def isPalindrome(self, head: ListNode | None) -> bool:
        mid=self.findmid(head)
        sec=mid.next
        mid.next=None
        sec=self.reverse(sec)
        first=head
        while sec is not None:
            if first.val!=sec.val:
                return False
            first=first.next
            sec=sec.next
        return True
        
