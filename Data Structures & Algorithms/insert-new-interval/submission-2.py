class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # check the end interval of the last one
        # check the start interval of the next one
        # if our interval to be inserted is in between insert
        # if our interval to be inserted is not in between then insert
        res = []

        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else:
                newInterval = [min(newInterval[0], intervals[i][0]),
                max(newInterval[1], intervals[i][1])]            
        
        res.append(newInterval)

        return res