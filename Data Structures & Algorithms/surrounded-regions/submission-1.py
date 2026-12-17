import copy

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # copy the board over
        # dfs on all of the o on the edge of the board
        # if true then add a marker like A or something
        # then loop over them again with the original 
        # then mark all non A Os as X
        replica = copy.deepcopy(board)
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        
        # dfs function to mark
        def dfs(r, c):
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]) or board[r][c] == 'X' or replica[r][c] == '1':
                return
            replica[r][c] = '1'
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            
        for r in range(len(board)):
            for c in range(len(board[0])):
                # skip non edge blocks
                if not (r == 0 or r == len(board)-1 or c == 0 or c == len(board[0])-1) or board[r][c] == 'X':
                    continue    
                dfs(r, c)

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == 'O' and replica[r][c] != '1':
                    board[r][c] = 'X'
                    