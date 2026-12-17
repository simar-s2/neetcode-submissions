"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # we can keep a hashmap with one to one mapping of the old
        # to their copy nodes
        # then we can dfs on all of the nodes
        # the dfs will return the current root that it created
        # 
        old_to_new = {}

        def dfs(node):
            if not node: return

            # if in already exists just return
            if node in old_to_new:
                return old_to_new[node]
            
            # build the copy
            copy = Node(node.val)
            old_to_new[node] = copy

            # for neighbors build out edges
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            
            return copy

        
        return dfs(node)
