class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # return output output[i] = product of all nums except ith index num
        # brute force approach: double for loop
        n = len(nums)
        output = [1] * n

        for i in range(n):
            for j in range(n):
                if j == i:
                    continue
                output[i] = nums[j] * output[i]

        return output
            
        