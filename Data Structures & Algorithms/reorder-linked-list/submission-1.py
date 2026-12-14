# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # measure length of input
        n = 0 
        curr = head
        while curr:
            n += 1
            curr = curr.next
        
        # split in two
        mid = (n + 1) // 2
        prev = None
        curr = head
        for _ in range(mid):
            prev = curr
            curr = curr.next 
        second_half = curr
        prev.next = None

        # reverse second half
        prev = None
        curr = second_half
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        second_half = prev

        # merge two halves
        source = head
        dest = second_half
        while source:
            temp = source.next
            source.next = dest
            source = temp
            source, dest = dest, source
        