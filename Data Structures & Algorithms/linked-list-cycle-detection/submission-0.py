# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr=head
        curr_fast=head
        while curr_fast and curr_fast.next:
            curr=curr.next
            curr_fast=curr_fast.next.next
            if curr==curr_fast: return True
        return False