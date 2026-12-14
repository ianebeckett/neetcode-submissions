# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def depth(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        return 1 + max(self.depth(root.left), self.depth(root.right))

    def diameterOfBinaryTree(self, root: optional[treenode]) -> int:
        if not root: return 0
        return max(
            self.depth(root.left) + self.depth(root.right),
            self.diameterOfBinaryTree(root.left),
            self.diameterOfBinaryTree(root.right),
        )