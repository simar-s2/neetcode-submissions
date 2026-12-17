# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minHeap = []

        for l in lists:
            cur = l
            while cur:
                heapq.heappush(minHeap, cur.val)
                cur = cur.next
        
        dummy = ListNode(0)
        cur = dummy
        while minHeap:
            val = heapq.heappop(minHeap)
            cur.next = ListNode(val)
            cur = cur.next

        return dummy.next
