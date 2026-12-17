# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node):
            if not node: return 0        # null = height 0

            left = dfs(node.left)        # get left height
            right = dfs(node.right)      # get right height

            if left == -1 or right == -1:    # unbalanced below
                return -1
            if abs(left - right) > 1:        # unbalanced here
                return -1

            return 1 + max(left, right)
                
        return True if dfs(root) != -1 else False