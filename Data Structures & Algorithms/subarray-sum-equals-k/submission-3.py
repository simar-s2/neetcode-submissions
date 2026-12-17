class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Input: nums = [2,-1,1,2], k = 2
        # prefixsum = [2, 1, 2, 4]
        # cur_sum - k check if exists in prefix sum
        # if exists then add how many counts of it
        res = cur_sum = 0
        prefix_sum_count = {0: 1}

        for num in nums:
            cur_sum += num

            if cur_sum - k in prefix_sum_count:
                res += prefix_sum_count[cur_sum - k]
            
            prefix_sum_count[cur_sum] = prefix_sum_count.get(cur_sum, 0) + 1

        return res
