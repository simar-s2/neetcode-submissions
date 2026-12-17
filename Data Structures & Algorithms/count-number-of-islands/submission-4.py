class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        rows, cols = len(grid), len(grid[0])

        visit = set()
        islands = 0
        def dfs(r, c):
            if r >= rows or c >= cols or r < 0 or c < 0 or grid[r][c] == '0':
                return
            if (r, c) in visit:
                return

            visit.add((r,c))
            grid[r][c] = '0'
            for dr, dc in directions:
                dfs(dr + r, dc + c)

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    dfs(r, c)
                    islands += 1
        
        return islands
            

                