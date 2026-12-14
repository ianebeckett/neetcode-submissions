# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> bool:
        if not root: return False
        queue = []
        queue.append(root)
        found_p = False
        found_q = False
        while len(queue):
            u = queue.pop()
            if u == p: found_p = True
            if u == q: found_q = True
            if found_p and found_q: return True
            if u.left: queue.append(u.left)
            if u.right: queue.append(u.right)
        return False

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root: return None 
        candidate = root
        while candidate:
            if candidate == p or candidate == q:
                return candidate
            if (
                self.isCommonAncestor(candidate, p, q)
                and not self.isCommonAncestor(candidate.left, p, q)
                and not self.isCommonAncestor(candidate.right, p, q)
            ):
                return candidate
            if self.isCommonAncestor(candidate.left, p, q):
                candidate = candidate.left
            elif self.isCommonAncestor(candidate.right, p, q):
                candidate = candidate.right
