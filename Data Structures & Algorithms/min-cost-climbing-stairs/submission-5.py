class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # dfs 
        memo = {0: cost[0], 1: cost[1]}
        def dfs(i):
            if i in memo:
                return memo[i]

            memo[i] = cost[i] + min(dfs(i - 1), dfs(i - 2))

            return memo[i]

        return min(dfs(len(cost) - 1), dfs(len(cost) - 2))