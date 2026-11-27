# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def findmid(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow
    def mergelist(self,h1:ListNode|None, h2:ListNode|None):
        dummy=ListNode(-1)
        cur=dummy
        while h1 is not None and h2 is not None:
            if h1.val<=h2.val:
                cur.next=h1
                h1=h1.next
            else:
                cur.next=h2
                h2=h2.next
            cur=cur.next
        if h1 is not None:
            cur.next=h1
        else:
            cur.next=h2
        return dummy.next

    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        mid=self.findmid(head)
        temp=mid.next
        mid.next=None
        left=self.sortList(head)
        right=self.sortList(temp)
        return self.mergelist(left,right)
        
