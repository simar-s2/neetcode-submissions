class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Input: nums = [1,2,4,5,6,7,8], k = 3
        # output: [5, 6, 7, 8, 1, 2, 4]
        # initial approach use an array of size k to store the ints
        # then build it out
        # another solution would be n^2 with O(1) space
        # basically loop over it and rotate all of them once:
        # Input: nums = [1,2,3,4,5,6,7,8], k = 4
        # rotate 1 steps to the right: [8,1,2,3,4,5,6,7]
        # rotate 2 steps to the right: [7,8,1,2,3,4,5,6]
        # rotate 3 steps to the right: [6,7,8,1,2,3,4,5]
        # rotate 4 steps to the right: [5,6,7,8,1,2,3,4]
        k %= len(nums)
        for _ in range(k):
            num = nums.pop()
            nums.insert(0, num)
                    