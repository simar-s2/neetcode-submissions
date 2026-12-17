class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

    def add(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = word

class Solution:
    def findWords(self, board, words):
        root = TrieNode()
        for w in words:
            root.add(w)

        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

        def dfs(r, c, node, word):
            if (r >= ROWS or r < 0 or c >= COLS or c < 0 or
            board[r][c] not in node.children or (r, c) in visit):
                return
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]

            if node.word:
                res.add(word)

            for dr, dc in directions:
                dfs(dr + r, dc + c, node, word)

            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
        
        return list(res)
            

            
        
            