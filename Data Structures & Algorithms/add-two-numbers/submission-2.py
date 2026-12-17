# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # two cases: each node sums nicely to last with sum <= 9 
        # the node sums >= 10 then we mod by 9 and add the remainder to next node
        # keep doing that until you reach end
        # one pass needed
        # Input: l1 = [6,2,3], l2 = [4,5,6]
        
        node1, node2 = l1, l2
        dummy = ListNode(0)
        cur = dummy
        carry = 0
        while node1 or node2:
            v1 = node1.val if node1 else 0
            v2 = node2.val if node2 else 0
            node_sum = v1 + v2 + carry
            carry = node_sum // 10
            if node_sum >= 10:
                cur.next = ListNode(node_sum % 10)
            else:
                cur.next = ListNode(node_sum)
            cur = cur.next
            node1 = node1.next if node1 else None
            node2 = node2.next if node2 else None
        
        if carry > 0:
            cur.next = ListNode(carry)

        return dummy.next
            
            