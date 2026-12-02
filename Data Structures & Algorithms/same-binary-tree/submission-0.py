# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
                # Both empty -> same
        if not p and not q:
            return True

        # One empty, or values differ -> not same
        if not p or not q or p.val != q.val:
            return False

        # Same here, so check left and right
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        
        