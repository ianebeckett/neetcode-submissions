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
        q = deque()
        q.append(root)

        while len(q):
            rightmost_node = None
            level_size = len(q)

            for _ in range(level_size):
                u = q.popleft()
                if u:
                    rightmost_node = u
                    q.append(u.left)
                    q.append(u.right)
            if rightmost_node:
                view.append(rightmost_node.val)
            
        return view