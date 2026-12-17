class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # dfs
        # place a queen then perform checks
        # attacked diagonally, horizontally or vertically?
        # if not move to next queen and check again
        # optimisation:
        # next queen cant be placed diagonal horizontal vertical
        # to the last queen
        # once all queens not attacking 
        # add solution to output array
        # then backtrack and start placing queens over 
        # in the second element of the 2d board
        board = [["."] * n for i in range(n)]
        res = []

        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            for c in range(n):
                if self.is_safe(r, c, board):
                    board[r][c] = "Q"
                    backtrack(r + 1)
                    board[r][c] = "."
            
        backtrack(0)
        return res


        
    def is_safe(self, r: int, c: int, board):
            row = r - 1
            while row >= 0:
                if board[row][c] == 'Q':
                    return False
                row -= 1

            row, col = r - 1, c - 1
            while row >= 0 and col >= 0:
                if board[row][col] == 'Q':
                    return False
                row -= 1
                col -= 1
            
            row, col = r - 1, c + 1
            while row >= 0 and col < len(board):
                if board[row][col] == 'Q':
                    return False
                row -= 1
                col += 1

            return True


            
