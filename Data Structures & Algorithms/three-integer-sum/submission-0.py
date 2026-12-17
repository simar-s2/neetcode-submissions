class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        n = len(nums)
        nums.sort()
        
        for i in range(n):
            if nums[i] > 0:
                break
            elif i > 0 and nums[i] == nums[i -1]:
                continue

            j, k = i + 1, n - 1
            while j < k:
                
                if nums[i] + nums[j] + nums[k] == 0:
                    output.append([nums[i], nums[j], nums[k]])
                    j, k = j + 1, k - 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
                    
                elif nums[i] + nums[j] + nums[k] < 0:
                    j += 1
                else:
                    k -= 1

        return output
            