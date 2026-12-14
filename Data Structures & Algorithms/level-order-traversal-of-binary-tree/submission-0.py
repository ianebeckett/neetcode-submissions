# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
       result = []
       q = collections.deque()
       q.append(root)

       while q:
        level = []
        for i in range(len(q)):
            u = q.popleft()
            if not u: continue
            level.append(u.val)
            q.append(u.left)
            q.append(u.right)
        if level: result.append(level)
       return result