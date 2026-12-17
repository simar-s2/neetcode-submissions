"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort the intervals
        # find if there any overlapping intervals
        # if overlapping add to res
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        
        count = 0
        res = 0
        s, e = 0, 0

        while s < len(intervals):
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            res = max(count, res)

        return res

