# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        prev = slow.next = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        firsthalf, secondhalf = head, prev

        while secondhalf:
            tmp1, tmp2 = firsthalf.next, secondhalf.next 
            firsthalf.next = secondhalf
            secondhalf.next = tmp1
            firsthalf, secondhalf = tmp1, tmp2

