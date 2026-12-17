"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # use 1:1 mapping hashmap
        # go level by level 
        # if not in old_to_new map create a copy
        # add all of the edges by adding neighbors to the q
        
        if not node: return None

        # hashmap 1:1 mapping old:new
        old_to_new = {}
        old_to_new[node] = Node(node.val)
        q = deque([node])

        while q:
            cur = q.popleft()
            for nei in cur.neighbors:
                if nei not in old_to_new:
                    old_to_new[nei] = Node(nei.val)
                    q.append(nei)
                # at the current copy append the copies neighbor who are also copies
                old_to_new[cur].neighbors.append(old_to_new[nei])

        return old_to_new[node]
        


