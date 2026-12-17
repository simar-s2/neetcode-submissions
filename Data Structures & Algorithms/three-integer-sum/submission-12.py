class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # dry run:
        # Input: nums = [-1,0,1,2,-1,-4]
        # sorted nums = [-4,-1,-1,0,1,2]

        res = []
        nums.sort()

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            if nums[i] > 0:
                break
            l, r = i + 1, len(nums) - 1
            while l < r:
                summ = nums[i] + nums[l] + nums[r]
                if summ == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                elif summ > 0:
                    r -= 1
                else:
                    l += 1
        
        return res