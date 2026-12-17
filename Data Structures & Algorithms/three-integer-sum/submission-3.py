class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ret = []

        for i in range(len(nums) - 2):
            # Skip duplicate values for 'i'
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            j, k = i + 1, len(nums) - 1
            while j < k:
                summ = nums[i] + nums[j] + nums[k]
                if summ < 0:
                    j += 1
                elif summ > 0:
                    k -= 1
                else:
                    ret.append([nums[i], nums[j], nums[k]])
                    # Move pointers to find next possible pair
                    j += 1
                    k -= 1
                    # Skip duplicates for 'j' and 'k'
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
        return ret
                
