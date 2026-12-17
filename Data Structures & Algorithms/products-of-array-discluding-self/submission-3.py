class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # return output output[i] = product of all nums except ith index num
        # brute force approach: double for loop
        # brute force approach time and space: O(n^2) and O(1)
        # optimised approach using three arrays: output, left pass and right pass
        # then multiplying right side and left side arrays together at respective ith points
        # nums = [1,2,4,6]
        # left = [1, 1, 2, 8]
        # right = [48,24,6,1]
        # Output: [48,24,12,8]

        n = len(nums)
        output, left, right = [0] * n, [1] * n, [1] * n

        for i in range(n):
            if i == 0: continue
            left[i] = left[i-1] * nums[i - 1]
        for i in range(n - 1, -1, -1):
            if i == n - 1: continue
            right[i] = right[i+1] * nums[i + 1]
        for i in range(n):
            output[i] = left[i] * right[i]


        return output
        