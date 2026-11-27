# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp=head
        cnt=0
        while temp is not None:
            cnt+=1
            temp=temp.next
        mid=cnt//2
        c=0
        temp=head
        while c<mid:
            c+=1
            temp=temp.next
        return temp
