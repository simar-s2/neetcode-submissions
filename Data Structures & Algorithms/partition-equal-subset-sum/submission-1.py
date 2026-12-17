class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Input: nums = [1,2,3,4]
        total = sum(nums)
        if total % 2 != 0: 
            return False
        
        target = total // 2
        n = len(nums)
        memo = [[-1] * (target + 1) for _ in range(n + 1)]

        def dfs(target, i):
            if target == 0:
                return True
            if i >= n or target < 0:
                return False
            if memo[i][target] != -1:
                return memo[i][target]
            
            memo[i][target] = dfs(target, i + 1) or dfs(target - nums[i], i + 1)
            return memo[i][target]

        return dfs(target, 0)
            
            