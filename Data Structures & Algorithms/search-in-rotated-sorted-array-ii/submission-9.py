class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        # Input: nums = [3,4,4,5,6,1,2,2], target = 1
        # Input: nums = [3,4,4,5,6,8,1,2], target = 8
        # Input: nums = [3,4,4,5,6,8,9,9], target = 8
        # nums=[1,0,1,1,1]
        # nums=[1,1,3,1]

        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return True
            elif nums[l] == nums[m]:
                l += 1
                continue
            elif nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            elif nums[r] >= nums[m]:
                if nums[m] < target <= nums[r] :
                    l = m + 1
                else:
                    r = m - 1

        return False
