# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None or head.next is None or k==0:
            return head
        
        l = 0
        temp = head

        while temp is not None:
            l += 1
            temp = temp.next
        
        k = k % l

        if k == 0 : 
            return head

        remain = l - k

        i = head

        for _ in range(1,remain):
            i = i.next
        
        newHead = i.next
        temp = newHead
        while temp.next:
            temp = temp.next
        
        temp.next = head
        
        i.next = None

        return newHead


        