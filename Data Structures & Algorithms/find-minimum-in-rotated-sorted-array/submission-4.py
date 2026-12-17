class Solution:
    def findMin(self, nums: List[int]) -> int:

        l, h = 0, len(nums) - 1
        
        # If the array isn't rotated at all (e.g., [1, 2, 3, 4])
        if nums[l] <= nums[h]:
            return nums[l]

        while l < h:
            m = (l + h) // 2
            
            if nums[m] > nums[h]:
                # Min is in the right half
                l = m + 1
            else:
                # Min is m or in the left half
                h = m
                
        return nums[l]
