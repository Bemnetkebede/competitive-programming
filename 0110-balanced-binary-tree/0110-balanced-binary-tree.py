# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(node):
            if not node:
                return node, 0
            left_node, height_left = dfs(node.left)
            right_node, height_right = dfs(node.right)
            if left_node is False or right_node is False:
                return False, 0
            diff = abs(height_left - height_right)
            if diff == 1 or diff == 0:
                if height_left > height_right:
                    return node, height_left + 1
                elif height_left < height_right:
                    return node, height_right + 1
                else:
                    return node, height_left + 1
            else:
                return False, 0
        return dfs(root)[0] is not False