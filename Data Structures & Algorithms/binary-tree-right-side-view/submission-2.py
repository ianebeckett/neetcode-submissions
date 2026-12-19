from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        view = []
        q = deque([root])

        while q:
            level_size = len(q)
            rightmost = None
            for _ in range(level_size):
                u = q.popleft()
                if not u:
                    continue
                rightmost = u
                if u.left:
                    q.append(u.left)
                if u.right:
                    q.append(u.right)
            if rightmost:
                view.append(rightmost.val)
    
                    
        return view