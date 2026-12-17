class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # go through the loop and keep marking all of the +ve integers
        # mark them 
        # if you encounter a -ve or > n + 1 ignore
        # go for second loop 
        # if you find any number that is not marked in the array
        # return that positive number
        # else return n + 1
        n = len(nums)
        for i in range(n):
            if nums[i] <= 0 or nums[i] > n:
                nums[i] = n + 1
        
        for num in nums:
            num = abs(num)
            if num > n:
                continue
            nums[num - 1] = -abs(nums[num - 1])
        
        for i in range(n):
            if nums[i] > 0:
                return i + 1
        
        return n + 1
        


        