class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Input: nums = [1,2,4,6]
        # prefix =  [1,  2,  8, 48]
        # postfix = [48, 48, 24, 6]
        # Output:   [48, 24, 12, 8]
        n = len(nums)
        prefix, postfix = [0] * n, [0] * n
        
        prev = 1
        for i, num in enumerate(nums):
            prefix[i] = prev * nums[i]
            prev = prefix[i]

        prev = 1
        for i, num in reversed(list(enumerate(nums))):
            postfix[i] = prev * nums[i]
            prev = postfix[i]
 
        res = []
        for i in range(n):
            left = prefix[i - 1] if i > 0 else 1  # product of everything before i
            right = postfix[i + 1] if i < n - 1 else 1  # product of everything after i
            res.append(left * right)
        return res
                  
