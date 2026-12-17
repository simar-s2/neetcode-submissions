class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}
        def dfs(i):
            if i < 0:
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = nums[i] + max(dfs(i - 2), dfs(i - 3))

            return memo[i]

        return max(dfs(n - 1), dfs(n - 2))