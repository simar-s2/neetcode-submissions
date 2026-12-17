class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Input: nums = [-1,0,1,2,-1,-4]
        # sorted: nums = [-4,-1,-1,0,1,2]
        nums.sort()
        res = []

        for i in range(len(nums)):
            l, r = i + 1, len(nums) - 1
            if i > 0 and nums[i - 1] == nums[i]:
                continue
            while l < r:
                summ = nums[i] + nums[l] + nums[r]
                if summ == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1
                elif summ < 0:
                    l += 1
                else:
                    r -= 1
            
        return res
                    