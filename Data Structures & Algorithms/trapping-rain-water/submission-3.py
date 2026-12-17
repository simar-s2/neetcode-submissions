class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        maxleft = 0
        maxright = 0
        rain = 0

        while left < right:
            if height[left] < height[right]:
                maxleft = max(maxleft, height[left])
                rain += maxleft - height[left]
                left += 1
            else:
                maxright = max(maxright, height[right])
                rain += maxright - height[right]
                right -= 1

        return rain
                
        
               