# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # iterate over all of the lists, add them into a min heap array
        # keep popping from heap and eventually end up with solution array

        minheap = []
        res = []

        for i in range(len(lists)):
            cur = lists[i]
            while cur:
                heapq.heappush(minheap , cur.val)
                cur = cur.next
        
        while minheap:
            value = heapq.heappop(minheap)
            res.append(value)

        dummy = ListNode(0)
        cur = dummy
        for val in res:
            cur.next = ListNode(val)
            cur = cur.next
        return dummy.next

