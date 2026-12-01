# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def check(node):
            if node is None:                  # step 1
                return 0

            left = check(node.left)           # step 2
            if left == -1:
                return -1

            right = check(node.right)         # step 3
            if right == -1:
                return -1

            if abs(left - right) > 1:         # step 4
                return -1

            return 1 + max(left, right)       # step 5

        return check(root) != -1  
        