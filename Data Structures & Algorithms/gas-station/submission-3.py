class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # brute force: loop over every path twice and check if possible
        # optimised: we need to calculate the difference
        # if diff is less than 0 then continue to next
        if sum(gas) < sum(cost): return -1

        total = 0
        res = 0
        for i in range(len(cost)):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                res = i + 1
        
        return res
