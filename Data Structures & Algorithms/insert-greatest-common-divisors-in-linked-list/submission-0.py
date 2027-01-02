# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next is None:
            return head

        def hcf(a,b):
            while b!=0:
                a,b = b ,a % b
            return a
        
        i = head
        j = head.next

        while j is not None:
            h = hcf(i.val , j.val)
            temp = ListNode(h)
            i.next = temp
            temp.next = j

            i = temp.next
            j = j.next
        
        return head

        