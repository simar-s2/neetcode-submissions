class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l = 0
        cur_sum = 0
        max_sum = nums[0]

        for r in range(len(nums)):
            if cur_sum < 0:
                cur_sum = 0
            cur_sum += nums[r]
            max_sum = max(max_sum, cur_sum)

        return max_sum