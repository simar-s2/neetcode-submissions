class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # 1. 
        # go over all of the board and tag O's that are at the edge with T
        # dfs on all of the T and turn them into T
        # 2. 
        # then go over and turn all of the O's into X because they are not at edge
        # 3. 
        # then turn all the T back into O
        rows, cols = len(board), len(board[0])

        def capture(r, c):
            if r >= rows or r < 0 or c >= cols or c < 0 or board[r][c] != 'O':
                return
            
            board[r][c] = 'T'
            capture(r - 1, c)
            capture(r, c - 1)
            capture(r + 1, c)
            capture(r, c + 1)
        
        # going row by row
        for r in range(rows):
            if board[r][0] == 'O':
                capture(r, 0)
            if board[r][cols - 1] == 'O':
                capture(r, cols - 1)
        
        # going col by col
        for c in range(1, cols - 1):
            if board[0][c] == 'O':
                capture(0, c)
            if board[rows - 1][c] == 'O':
                capture(rows - 1, c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'T':
                    board[r][c] = 'O'



        

            
        