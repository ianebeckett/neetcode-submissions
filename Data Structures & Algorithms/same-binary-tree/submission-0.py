# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # check both not null to preclude invoking val on `None`
        if not p: return not q
        if not q: return not p

        if p.val != q.val: return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(q.right, p.right)