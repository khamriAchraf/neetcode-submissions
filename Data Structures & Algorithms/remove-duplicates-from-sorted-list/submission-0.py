# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen=set()
        curr, prev=head, None
        while curr:
            if curr.val in seen:
                print("removing duplicate ", curr.val)
                prev.next=curr.next
            else:
                seen.add(curr.val)
                prev=curr
            curr=curr.next
        return head