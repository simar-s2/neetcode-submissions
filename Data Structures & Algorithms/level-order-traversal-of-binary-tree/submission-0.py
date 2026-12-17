# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        queue = collections.deque()
        queue.append(root)
        result = []

        while queue:
            level = len(queue)
            current_level_nodes = []
            
            for i in range(level):
                currentnode = queue.popleft()
                current_level_nodes.append(currentnode.val)

                if currentnode.left:
                    queue.append(currentnode.left)

                if currentnode.right:
                    queue.append(currentnode.right)
            
            result.append(current_level_nodes)

        return result



