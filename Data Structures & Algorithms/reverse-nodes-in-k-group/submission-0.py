# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cur = head
        count = 0
        while cur:
            count += 1
            cur = cur.next

        groups = count // k

        dummy = ListNode(0, head)
        group_prev = dummy
        cur = head

        for _ in range(groups):
            prev = None
            for _ in range(k):
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp

            group_prev.next.next = cur
            new_group_prev = group_prev.next
            group_prev.next = prev
            group_prev = new_group_prev

        return dummy.next



