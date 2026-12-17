class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # multisource bfs
        # we need to go over all of the elements in the array
        # add each treasure chest to a q
        # then iterate over all items in the q checkout all 4 directions
        # add directions to the q if number is inf
        # if number is -1 or 0 dont add
        # keep doing until nothing left in queue and nothing to return
        q = deque()
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        rows, cols = len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append([r, c])
        
        cur_distance = 1
        while q:
            q_len = len(q)
            for i in range(q_len):
                value = q.popleft()
                for r, c in directions:
                    if (value[0] + r >= rows or value[0] + r < 0 or value[1] + c >= cols or value[1] + c < 0 or
                    grid[value[0] + r][value[1] + c] != 2147483647):
                        continue
                    else:
                        q.append([value[0] + r, value[1] + c])
                        grid[value[0] + r][value[1] + c] = cur_distance
            cur_distance += 1




