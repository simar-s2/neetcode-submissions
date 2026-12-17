class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # Input: nums = [2,4,10,1,5], k = 2
        def split(largest):
            sub_array = 1
            cur_sum = 0
            for num in nums:
                cur_sum += num
                if cur_sum > largest:
                    sub_array += 1
                    if sub_array > k:
                        return False
                    cur_sum = num
            return True


        l, r = max(nums), sum(nums)
        res = r
        while l <= r:
            m = (l + r) // 2

            if split(m):
                res = m
                r = m - 1
            else:
                l = m + 1
        
        return res
