class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixsum = {}
        prefixsum[0] = 1
        res = cur_sum = 0

        for i in range(len(nums)):
            cur_sum += nums[i]
            res += prefixsum.get(cur_sum - k, 0)
            prefixsum[cur_sum] = 1 + prefixsum.get(cur_sum, 0)
        
        return res
            
