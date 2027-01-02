class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        direction = [(0,-1) , (-1,0) , (1,0) , (0,1)]
        visited = set()
        def dfs(r , c , k):
            if k == len(word):
                return True
            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or (r, c) in visited
                or board[r][c] != word[k]
            ):
                return False

            visited.add((r,c))
            for dr, dc in direction:
                if dfs(r + dr, c + dc, k + 1):
                    return True
            visited.remove((r,c))
            return False
            
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0] and dfs(i, j, 0):
                    return True
        return False

                    

        
        