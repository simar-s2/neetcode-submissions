class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        max_area = float('-inf')

        while i < j:
            cur_area = (j - i) * min(heights[j], heights[i])
            max_area = max(cur_area, max_area)
            if heights[i] < heights[j]:
                i += 1
            elif heights[j] < heights[i]:
                j -= 1
            else:
                i += 1

        return max_area