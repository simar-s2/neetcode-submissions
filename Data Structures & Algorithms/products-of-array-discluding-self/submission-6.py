class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Input: nums = [1,2,4,6]
        # prefix =  [1, 2, 8, 24]
        # postfix = []
        # Output:   [48, 24, 12, 8]
        n = len(nums)
        prefix, postfix = [0] * n, [0] * n
        
        prefix[0] = postfix[n - 1] = 1
        for i in range(1, n):
            prefix[i] = nums[i - 1] * prefix[i - 1]

        for i in range(n - 2, -1, -1):
            postfix[i] = nums[i + 1] * postfix[i + 1]
 
        res = [0] * n
        for i in range(n):
            res[i] = prefix[i] * postfix[i]
        
        return res
                  
