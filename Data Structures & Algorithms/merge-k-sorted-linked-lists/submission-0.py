# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        if l1 is None:
            return l2
        if l2 is None:
            return l1
        
        if l1.val < l2.val:
            l1.next = self.mergeTwoLists(l1.next , l2)
            return l1
        else:
            l2.next = self.mergeTwoLists(l1 , l2.next)
            return l2

        return None    
    
    def partitionAndMerge(self, start, end, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if start > end:
            return None

        if start == end:
            return lists[start]

        mid = start + (end - start) // 2

        l1 = self.partitionAndMerge(start, mid, lists)
        l2 = self.partitionAndMerge(mid + 1, end, lists)

        return self.mergeTwoLists(l1, l2)

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        n = len(lists)

        if n == 0:
            return None
        return self.partitionAndMerge(0 , n - 1 , lists )