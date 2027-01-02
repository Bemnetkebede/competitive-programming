# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def dfs(node , val):
            if not node:
                return val
            if not node.left and not node.right:
                val += str(node.val) + ","
            val = dfs(node.left , val)
            val = dfs(node.right , val)
            return val
        return dfs(root1, "") == dfs(root2, "") 
    

    
        