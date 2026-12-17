class Solution:
    def climbStairs(self, n: int) -> int:
        
        memo = {1:1, 2:2}
        def dfs(i):
            if i in memo: return memo[i]

            total = dfs(i - 1) + dfs(i - 2)
            memo[i] = total

            return total
        
        return dfs(n)