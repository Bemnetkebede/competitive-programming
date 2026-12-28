class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()
        max_area = 0
        direction = [(0,-1),(-1,0),(1,0),(0,1)]
        def dfs(r,c):
            visited.add((r,c))
            size = 1
            for nr,nc in direction:
                dr , dc = nr + r , nc + c
                if 0 <= dr < row and 0 <= dc < col and (dr,dc) not in visited:
                    if grid[dr][dc] == 1:
                        size += dfs(dr, dc)
            return size
        for i in range(row):
            for j in range(col):
                if (i,j)  not in visited and grid[i][j] == 1:
                        max_area = max(max_area, dfs(i, j))
        return max_area

        