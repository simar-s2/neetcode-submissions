class Solution:
    def rob(self, nums: List[int]) -> int:
        # the first and the last house cannot be robbed
        # if we robbed the first house then in all cases we cannot rob the last house i need a way to track that
        # once robbed then it is the same question as house robber 1
        
        if len(nums) == 1: return nums[0]

        def solve(houses):
            if not houses: return 0
            if len(houses) == 1: return houses[0]

            dp = [0] * len(houses)

            dp[0] = houses[0]
            dp[1] = max(houses[0], houses[1])

            for i in range(2, len(houses)):
                dp[i] = max(houses[i] + dp[i - 2], dp[i - 1])
            
            return dp[-1]

        return max(solve(nums[1:]), solve(nums[:-1]))
