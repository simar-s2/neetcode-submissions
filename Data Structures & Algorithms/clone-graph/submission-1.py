"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # we can use hashmap with 1:1 mapping to keep track of nodes
        # if exists then we loop through all neighbors and call dfs
        # add the edge to it by adding to its neighbors
        
        # hashmap 1:1 mapping old:new
        old_to_new = {}
        
        def dfs(node):
            # if exists in the hashmap already been created
            if node in old_to_new:
                return old_to_new[node]

            copy = Node(node.val)
            old_to_new[node] = copy

            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            return copy
            
        return dfs(node) if node else None

