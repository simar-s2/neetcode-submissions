class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 1-9 digits without duplicates
        # column 1-9 without dups
        # 3 x 3 grid 1-9 without dups
        # to iterate rows we go column wise
        hashmap = defaultdict(int)

        # row check
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] != '.': hashmap[board[i][j]]  += 1
                if hashmap[board[i][j]] > 1:
                    return False
            hashmap = defaultdict(int)
        
        # col check
        for i in range(len(board[0])):
            for j in range(len(board)):
                if board[j][i] != '.': hashmap[board[j][i]]  += 1
                if hashmap[board[j][i]] > 1:
                    return False
            hashmap = defaultdict(int)
                
        # cols go 0, 1, 2 x 3
        # rows go 0, 1, 2 x 3
        # grid goes 1-9
        # 3x3 grid check
        for i in range(9):
            start_row = (i // 3) * 3
            start_col = (i % 3) * 3
            for j in range(start_row, start_row + 3):
                for k in range(start_col, start_col + 3):
                    if board[j][k] != '.': hashmap[board[j][k]]  += 1
                    if hashmap[board[j][k]] > 1:
                        return False

            hashmap = defaultdict(int)

        return True

                



