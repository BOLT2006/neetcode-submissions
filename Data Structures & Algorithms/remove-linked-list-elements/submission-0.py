class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:

        # Remove matching nodes from the beginning
        while head is not None and head.val == val:
            head = head.next

        temp = head

        # Remove matching nodes from the remaining list
        while temp is not None and temp.next is not None:
            if temp.next.val == val:
                temp.next = temp.next.next
            else:
                temp = temp.next

        return head