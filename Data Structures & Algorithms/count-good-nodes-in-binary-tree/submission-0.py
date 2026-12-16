INF = 10**18

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        num_good = 0
        stack = []
        stack.append(root)
        greatest = -INF

        while stack:
            next_greatest = greatest
            u = stack.pop()
            if not u: continue
            if u.val >= greatest:
                num_good += 1
                next_greatest = max(next_greatest, u.val)
            stack.append(root.right)
            stack.append(root.left)
            greatest = next_greatest

        return num_good

