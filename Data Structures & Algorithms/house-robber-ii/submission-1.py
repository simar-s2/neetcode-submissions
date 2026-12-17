class Solution:
    def rob(self, nums: List[int]) -> int:
        # Input: nums = [2,9,8,3,6]
        def helper(nums):
            rob1, rob2 = 0, 0

            for num in nums:
                temp = max(rob1 + num, rob2)
                rob1 = rob2
                rob2 = temp
            
            return rob2
        
        return max(nums[0], helper(nums[1:]), helper(nums[:-1]))