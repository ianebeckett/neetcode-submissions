# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        curr = head
        while curr:
            size += 1
            curr = curr.next
            
        target = size - n

        prev = None
        curr = head
        for i in range(target):
            prev = curr
            curr = curr.next
        
        if curr == head:
            prev = curr
            curr = curr.next
            prev.next = None
        else:
            prev.next = curr.next
            curr.next = None
            curr = head

        return curr