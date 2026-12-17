# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        dummy = root
        cur = root

        if not root:
            node = TreeNode(val)
            root = node
            return root

        
        while True:
            if cur.val > val and cur.left:
                cur = cur.left
                continue
            elif cur.val < val and cur.right:
                cur = cur.right
                continue

            node = TreeNode(val)
            if cur.val > val:
                cur.left = node
            else:
                cur.right = node

            break
            
        
        return root


            
            
