class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums.sort()

        if len(nums) == 1: return nums[0]

        for i in range(1, len(nums)):
            if nums[i - 1] == nums[i]:
                return nums[i]