class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted in non decreasing order -> two pointer
        # go through array with l,r pointer
        # if sum < target l += 1
        # if sum > target r += 1
        # else return [l, r]
        l, r = 0, len(numbers) - 1
        while l < r:
            if numbers[l] + numbers[r] < target:
                l += 1
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                return [l + 1, r + 1]




