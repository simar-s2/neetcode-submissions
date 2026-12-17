class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # brute force: loop over every path twice and check if possible
        # optimised: we need to calculate the difference
        # if diff is less than 0 then continue to next
        n = len(cost)
        for i in range(n):
            diff = gas[i] - cost[i]
            if diff < 0:
                continue
            else:
                tank = 0
                complete = True
                for j in range(n):
                    tank += gas[(i + j) % n] - cost[(i + j) % n]
                    if tank < 0:
                        complete = False
                        break
                if complete: return i
        return -1
