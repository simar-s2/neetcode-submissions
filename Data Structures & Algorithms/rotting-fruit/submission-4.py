class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # go through grid find rotten oranges
        # place them in queue
        # start multisource bfs looping over each rotten oranges children
        # if orange is adjacent make it rotten 
        # if empty return
        # increment the time var
        # continue until all oranges rotten
        # also keep count of total oranges
        # if all oranages rotten then return time
        # else return -1    
        total_fruit = 0
        rotten_oranges = 0
        q = deque()
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 or grid[r][c] == 2: total_fruit += 1
                if grid[r][c] == 2: 
                    q.append((r, c))
                    rotten_oranges += 1

        time = 0
        while q and rotten_oranges < total_fruit:
            len_q = len(q)
            while len_q > 0:
                r, c = q.popleft()
                len_q -= 1

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr >= 0 and nr < len(grid) and nc >= 0 and nc < len(grid[0]) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        rotten_oranges += 1

            time += 1
        
        return time if rotten_oranges == total_fruit else -1
            

            

                


                
