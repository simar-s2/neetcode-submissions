class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # return value largest product in contiguos subarray
        # keep count of curmin and curmax products using variables
        # this will allow us to handle the negative numbers edge cases
        # when num is 0 we dont do anything and keep our curmax and curmin to 1
        res = nums[0]
        cur_min, cur_max = 1, 1

        for num in nums:
            temp = num * cur_max
            cur_max = max(num * cur_max, num * cur_min, num)
            cur_min = min(temp, num * cur_min, num)
            res = max(cur_max, res)

        return res
