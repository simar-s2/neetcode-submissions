class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dfs approach

        memo = {}

        def dfs(total):
            if total == 0:
                return 0
            if total in memo:
                return memo[total]
            if total < 0:
                return float('inf')
            
            memo[total] = min(1 + dfs(total - c) for c in coins)
            return memo[total]
        
        min_coins = dfs(amount)
        return min_coins if min_coins != float('inf') else -1