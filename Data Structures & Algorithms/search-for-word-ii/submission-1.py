class TrieNode:
    # trie initial constructor class
    def __init__(self):
        self.children = defaultdict(str)
        self.word = None

    # add function
    def add(self, word):
        # put cur at root
        cur = self
        # for char in word
        for c in word:
            # if char is not in the children
            if c not in cur.children:
                # add at the key char += 1
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # make the trie
        root = TrieNode()

        # run add function over the words list
        for word in words:
            root.add(word)

        rows, cols = len(board), len(board[0])
        # visit set to track which parts of board we went to per dfs
        # res to track the result and make sure we dont duplicate
        visit, res = set(), set()
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        
        # dfs takes row, col, the cur node and the word built so far
        def dfs(r, c, node, word):
            # checks to see if position in in visit
            # if out of bounds
            # if the current char not in the children hashmap
            if (r >= rows or c >= cols or r < 0 or c < 0
                or (r, c) in visit or board[r][c] not in node.children):
                return
            
            visit.add((r, c))
            word += board[r][c]
            node = node.children[board[r][c]]
            if node.word == word:
                res.add(word)
            
            for dr, dc in directions:
                dfs(dr + r, dc + c, node, word)

            visit.remove((r, c))
        
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root, "")

        return list(res)
            