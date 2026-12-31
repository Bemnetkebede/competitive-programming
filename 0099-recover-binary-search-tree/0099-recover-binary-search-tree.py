class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        
        prev = first = second = None
        
        def dfs(node: TreeNode | None) -> None:
            nonlocal prev, first, second
            if not node:
                return

            dfs(node.left)

            if prev and prev.val > node.val:
                if not first:
                    first = prev
                second = node
            prev = node

            dfs(node.right)

        dfs(root)
        if first and second:
            first.val, second.val = second.val, first.val