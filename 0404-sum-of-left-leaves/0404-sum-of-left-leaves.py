# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        def dfs(node , sumOfLeft):
            if not node:
                return sumOfLeft
            if node.left:
                if not node.left.left and not node.left.right:
                      sumOfLeft += node.left.val

            sumOfLeft = dfs(node.left , sumOfLeft)
            sumOfLeft = dfs(node.right , sumOfLeft)
        

            return sumOfLeft
        return dfs(root ,0)
            

            

            

        