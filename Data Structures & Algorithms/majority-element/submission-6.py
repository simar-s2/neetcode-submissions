class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # brute force:
        # use defaultdict and add all of the numbers and their frequency in
        # optimised:
        # boyer-moore voting algorithm
        majority = nums[0]
        count = 1
        for i in range(1, len(nums)):
            if count == 1 and nums[i] != majority:
                majority = nums[i]
                continue
            if nums[i] != majority:
                count -= 1
            else:
                count += 1

        return majority

