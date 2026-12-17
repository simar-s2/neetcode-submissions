class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # we can start at the two ends the pacific and the atlantic oceans
        # while going through we can have two sets
        # for every edge with ocean keep calling dfs to search how far
        # we can go with that choice in every direction
        # one for each, keep adding (r, c) to the set at the end of the dfs
        # if the len(prev) position is >= because in reverse water would flow down
        # else just stop the search right there
        # then at the end check where the sets overlap
        # that is where the water can flow into both oceans
        # append that to a list and return

        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        rows, cols = len(heights), len(heights[0])
        
        def dfs(r, c, prev, visit):
            if (r >= rows or r < 0 or c >= cols or c < 0 or prev > heights[r][c] or (r, c) in visit): 
                return
        
            visit.add((r, c))

            for dr, dc in directions:
                dfs(r + dr, c + dc, heights[r][c], visit)
            

        visit_p = set()
        visit_a = set()

        # go row by row first
        for r in range(rows):
            # pacific
            dfs(r, 0, 0, visit_p)
            # atlantic
            dfs(r, cols - 1, 0, visit_a)
        
        for c in range(cols):
            # pacific
            dfs(0, c, 0, visit_p)
            # atlantic
            dfs(rows - 1, c, 0, visit_a)

        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in visit_p and (r, c) in visit_a:  
                    res.append([r, c])
        
        return res

        

            

