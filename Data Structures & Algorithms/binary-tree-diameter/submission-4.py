# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    diameter = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root ==None:
            return 0
        lH = self.diameterOfBinaryTree(root.left)
        rH = self.diameterOfBinaryTree(root.right)
        self.diameter = max( self.diameter ,  lH + rH)
        return 1 + max( lH , rH)
        return self.diameter


        