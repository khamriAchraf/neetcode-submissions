# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head: return None
        current = head
        o1=None
        while current:
            o2=current.next
            current.next=o1
            o1=current
            current=o2
        return o1
        