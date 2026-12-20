# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        secondHalfHead = slow.next
        curr = secondHalfHead
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        secondHalfHead = prev
        slow.next = None
        firstHalfHead = head

        while secondHalfHead:
            temp1, temp2 = firstHalfHead.next, secondHalfHead.next
            firstHalfHead.next = secondHalfHead
            secondHalfHead.next = temp1
            firstHalfHead = temp1
            secondHalfHead = temp2
        
