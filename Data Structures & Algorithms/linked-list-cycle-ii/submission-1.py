# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        i = head
        j = head

        while j is not None and j.next is not None:
            i = i.next
            j = j.next.next

            if i == j:
                i = head
                while i != j:
                    i = i.next
                    j = j.next
                return i
        return None
        
