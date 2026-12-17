class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # start from the back so bottom up
        # base case dp[len(nums)] = 1 because that is one subsequence in the array always
        # work back at each dp[] using two for loops and add the subsequence from before 
        # which is cached in the dp array
        
        dp = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(dp[i], 1 + dp[j])

        return max(dp)