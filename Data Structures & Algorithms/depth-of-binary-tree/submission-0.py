# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
            # STOP: no node means depth 0
        if root is None:
            return 0

        # get the depth of each side
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        # deeper side + 1 for this node
        return 1 + max(left, right)
        