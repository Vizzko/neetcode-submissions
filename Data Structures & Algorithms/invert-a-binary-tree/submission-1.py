# Invert Binary Tree = make a mirror image of the tree.
# We move the links between nodes. The values don't change.
#
# Pattern to remember: STOP, SWAP, REPEAT

class Solution:
    # Takes the top node of a tree, returns a node (or None)
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # root = the node this call is working on right now
        # ("you are here"). Each call has its own root.

        # STOP (base case)
        # No node here, so go back.
        # Stops the recursion, avoids a crash on None.left,
        # and handles an empty tree.
        if root is None:
            return None

        # SWAP
        # The left and right children change places.
        # Everything below them moves along too.
        root.left, root.right = root.right, root.left

        # REPEAT (recursion = the function calls itself)
        # This call PAUSES until the new call finishes.

        # First, finish the whole left side
        self.invertTree(root.left)

        # Then, do the whole right side
        self.invertTree(root.right)

        # Return only this node. The rest of the tree can be
        # reached through its left and right links.
        # The first call returns the top of the whole tree,
        # and LeetCode turns it into the output list.
        return root


# Example
#
#   Before:               After:
#         4                     4
#       /   \                 /   \
#      2     7               7     2
#     / \   / \             / \   / \
#    1   3 6   9           9   6 3   1
#
# Order of swaps: 4 -> 7 -> 9 -> 6 -> 2 -> 3 -> 1
#
# Time:  O(n), each node is visited once
# Space: O(h), h = height of the tree (paused calls take memory)