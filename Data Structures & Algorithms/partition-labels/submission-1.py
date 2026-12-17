class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        hashmap = defaultdict(int)

        for i, c in enumerate(s):
            hashmap[c] = i
        
        size = max_index = 0
        res = []
        for i, c in enumerate(s):
            size += 1
            max_index = max(max_index, hashmap[c])

            if i == max_index:
                res.append(size)
                size = 0
        
        return res
                