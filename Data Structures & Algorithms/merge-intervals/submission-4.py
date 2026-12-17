class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # cases: non overlapping, overlapping
        # intervals = [[1,4],[2,5],[3,6]]
        intervals.sort()
        res = [intervals[0]]

        if len(intervals) == 1:
            return res
        
        for i in range(1, len(intervals)):
            # overlapping
            if res[-1][1] >= intervals[i][0]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            # non overlapping
            else:
                res.append(intervals[i])
        
        return res