# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next is None:
            return head

        
        i = head
        j = head.next

        while j is not None:
            h =  math.gcd(i.val , j.val)
            temp = ListNode(h)
            i.next = temp
            temp.next = j

            i = temp.next
            j = j.next
        
        return head

        