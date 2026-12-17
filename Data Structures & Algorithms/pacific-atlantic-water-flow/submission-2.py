class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # start at top and left pacific
        # go from all nodes surrounding pacific 
        # if node height >= prev height
        # keep going and see how far you reach
        # repeat same with bottom and right for atlantic
        # mark all of them in a grid where its atlantic and whre pacific
        # then loop over and check where you see a and p marked in the grid
        # then return list of all r, c where we see a and p

        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        rows, cols = len(heights), len(heights[0])

        def dfs(r, c, prev_height, visit):
            if r >= rows or r < 0 or c >= cols or c < 0 or heights[r][c] < prev_height or (r, c) in visit: return
            
            visit.add((r, c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                dfs(nr, nc, heights[r][c], visit)

        visit_a = set()
        visit_p = set()

        for r in range(rows):
            dfs(r, 0, heights[r][0], visit_p)
            dfs(r, cols - 1, heights[r][cols - 1], visit_a)

        for c in range(cols):
            dfs(0, c, heights[0][c], visit_p)
            dfs(rows - 1, c, heights[rows-1][c], visit_a)

        res = []
        for row, col in visit_a & visit_p:
            res.append([row, col])

        return res
