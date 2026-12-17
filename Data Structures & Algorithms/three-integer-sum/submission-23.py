class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort the nums
        # three for loops 
        # one loop then two pointer since nums sorted
        # sorted nums = [-4,-1,-1,0,1,2]
        # 
        nums.sort()
        res = []
        n = len(nums)
        for i in range(n - 2):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, n - 1
            while l < r:
                summ = nums[i] + nums[l] + nums[r]

                if summ < 0:
                    l += 1
                elif summ > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res
            
        

                