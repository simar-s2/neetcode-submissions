class Solution:
    def rob(self, nums: List[int]) -> int:
        # Input: nums = [1,1,3,3]
        # cannot rob two adjacent houses
        rob1, rob2 = 0, 0

        for num in nums:
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp
        return rob2