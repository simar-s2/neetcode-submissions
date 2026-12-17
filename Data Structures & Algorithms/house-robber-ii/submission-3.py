class Solution:
    def rob(self, nums: List[int]) -> int:
        # the first and the last house cannot be robbed
        # if we robbed the first house then in all cases we cannot rob the last house i need a way to track that
        # once robbed then it is the same question as house robber 1
        if len(nums) == 1: return nums[0]

        # Base case: out of bounds
        def dfs(i, houses, memo):
            if i >= len(houses): return 0

            if i in memo: return memo[i]
            
            # Choice 1: Rob this house, skip the next
            rob_this = houses[i] + dfs(i + 2, houses, memo)
            # Choice 2: Skip this house, move to the immediate next
            skip_this = dfs(i + 1, houses, memo)
            
            memo[i] = max(rob_this, skip_this)

            return memo[i]

        # Run DFS on Scenario A and Scenario B
        return max(dfs(0, nums[:-1], {}), dfs(0, nums[1:], {}))
