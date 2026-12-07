# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        slow=head
        fast=head
        first=head
        while fast  and fast.next:
            slow=slow.next
            fast=fast.next.next

        
        second=slow.next
        slow.next=None

        prev=None
        curr=second
        while curr:
            new_node=curr.next
            curr.next=prev
            prev=curr
            curr=new_node

        second=prev
        while second:
            first_next=first.next
            second_next=second.next

            first.next=second
            second.next=first_next

            first=first_next
            second=second_next

        return 