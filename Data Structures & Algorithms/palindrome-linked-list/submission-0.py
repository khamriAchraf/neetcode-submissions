# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        list_length = 0
        curr=head
        while curr:
            curr=curr.next
            list_length+=1
        
        half_start = list_length//2 if list_length%2==0 else list_length//2+1

        pos=0
        curr=head
        while pos!=half_start:
            curr=curr.next
            pos+=1
        
        half=curr
        reversed=ListNode()
        prev = None
        while curr:
            tmp=curr.next
            curr.next=prev
            prev=curr
            curr=tmp

        list, reversed_list= head, prev
        while list and reversed_list:
            if list.val !=reversed_list.val: return False
            list=list.next
            reversed_list=reversed_list.next
        return True