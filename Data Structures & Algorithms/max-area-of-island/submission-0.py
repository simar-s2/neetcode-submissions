class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        max_area = 0

        def dfs(r, c, grid):
            if r >= ROWS or c >= COLS or r < 0 or c < 0 or grid[r][c] == 0:
                return 0

            grid[r][c] = 0
            area = 1

            for direction in directions:
                area += dfs(r + direction[0], c + direction[1], grid)
            
            return area

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                area = dfs(r, c, grid)
                if area > 0:
                    max_area = max(area, max_area)

        return max_area

