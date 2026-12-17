class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        together = []
        stack = []

        for i in range(len(position)):
            together.append([position[i], speed[i]])

        together.sort(reverse=True)
        
        for i in range(len(together)):
            time_taken = (target - together[i][0]) / together[i][1]
            stack.append(time_taken)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
            
        return len(stack)