class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # intervals = [[1,3],[2,3],[3,7],[6,6]]
        # queries = [1, 2, 3, 6, 7, 8]
        # sort intervals and queries
        # start at the queries check interval
        output = []

        for q in queries:
            size = -1
            for l, r in intervals:
                if l <= q <= r:
                    if size == -1 or (r - l + 1) < size:
                        size = r - l + 1

            output.append(size)
                    
        return output




