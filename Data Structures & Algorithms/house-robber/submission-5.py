class Solution:
    def rob(self, nums: List[int]) -> int:
        # cases: rob 1st house skip second, rob 2nd house skip 1st and 3rd
        # store all of the values if you rob that paritcular house then sum them up 
        dp = [0] * (len(nums))
        if len(nums) == 1: return nums[0]
        dp[0], dp[1] = nums[0], max(nums[0], nums[1])

        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], nums[i] + dp[i - 2])
        
        return dp[-1]