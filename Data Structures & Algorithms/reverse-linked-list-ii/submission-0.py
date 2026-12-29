# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        dummy = ListNode()
        dummy.next = head

        prev = dummy

        for i in range(1 , left):
            prev = prev.next

        curr = prev.next

        t = right - left

        for i in range(1 , t + 1):
            temp = prev.next
            prev.next = curr.next
            curr.next = curr.next.next
            prev.next.next = temp

        return dummy.next

        