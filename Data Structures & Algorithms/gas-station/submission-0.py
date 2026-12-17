class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # brute force solution traverse array from each gas station
        # check if you can circle back to original gas station
        # if no circle backs possible stop
        # if you can circle back return that station
        n = len(cost)

        for i in range(n):
            tank = 0
            complete = True
            for j in range(n):
                tank += gas[(i + j) % n] - cost[(i + j) % n]
                if tank < 0: 
                    complete = False
                    break

            if complete: return i
        
        return -1
