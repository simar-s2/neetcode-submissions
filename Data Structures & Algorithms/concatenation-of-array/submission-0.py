class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * 2 * n
        i = len(ans)
        while i > 0:
            ans[i - 1] = nums[(i-1)%n]
            i -= 1
        
        return ans
        