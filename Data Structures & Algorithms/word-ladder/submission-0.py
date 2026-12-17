class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        
        # build adjacency list
        # nei = {
        # *at = cat, bat
        # c*t = cat
        # ca* = cat
        # } is an example of how it might look for patterns for cat
        nei = defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                nei[pattern].append(word)

        visit = set([beginWord])
        q = collections.deque([beginWord])
        res = 1

        # breadth first search to search layer by layer
        while q:
            # loop over the q at that length
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                # to find neighbors of that word
                # build the pattern out
                # then loop over the nei hashmap
                # if you find a word that isnt in visit
                # add it to visit and add it to q
                # else skip
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1 :] 
                    for neighbor in nei[pattern]:
                        if neighbor not in visit:
                            visit.add(neighbor)
                            q.append(neighbor)

            res += 1

        return 0


        


        

