# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        l = []
        temp = head

        while temp is not None:
            l.append(temp.val)
            temp = temp.next

        l.reverse()

        dummy = ListNode()
        temp = dummy

        for num in l:
            temp.next = ListNode(num)
            temp = temp.next

        head = dummy.next

        return head