class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointers l, r
        # if height at l < r: l += 1
        # else r -= 1
        # keeping track of max area
        # return max area
        # Input: height = [1,7,2,5,4,7,3,6]
        # 
        l, r = 0, len(heights) - 1
        max_height = 0
        while l < r:
            height = min(heights[r], heights[l]) * (r - l)
            max_height = max(max_height, height)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return max_height
                
            
            

            