# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
       result = []
       if not root: return result
       q = collections.deque()
       q.append(root)
       while q:
        level = []
        for i in range(len(q)):
            u = q.popleft()
            level.append(u.val)
            if u.left: q.append(u.left)
            if u.right: q.append(u.right)
        result.append(level)
       return result