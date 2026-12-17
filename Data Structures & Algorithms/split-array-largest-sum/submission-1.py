class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(largest):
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
            if can_split(m):
                res = m
                r = m - 1
            else:
                l += 1
        
        return res
