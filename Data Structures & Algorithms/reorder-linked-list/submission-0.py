# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        slow = head
        fast = head

        # 1. Find middle
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        
        #2.Split 
        second = slow.next
        slow.next  = None

         # 3. Reverse second half
        second = self.reverseList(second)

         # 4. merge
        first = head
        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2



    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None or head.next is None:
            return head

        last = self.reverseList(head.next)

        head.next.next = head
        head.next = None

        return last
        
        