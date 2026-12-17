class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []

        for i in range(len(nums) - k + 1):
            max_num = -10001
            for j in range(i, i + k):
                if nums[j] > max_num: max_num = nums[j]
            
            res.append(max_num)

        return res
                