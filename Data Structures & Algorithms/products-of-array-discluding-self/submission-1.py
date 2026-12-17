class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix, postfix, res = [0] * n, [0] * n, [0] * n

        prefix[0] = postfix[n - 1] = 1
        for i in range(1, n):
            prefix[i] = nums[i - 1] * prefix[i - 1]
        for i in range(n - 2, -1, -1):
            postfix[i] = nums[i + 1] * postfix[i + 1]

        for i in range(0, n):
            res[i] = prefix[i] * postfix[i]

        return res
        