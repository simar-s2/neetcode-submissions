class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = []
        stack = []

        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        
        for i in range(len(pair)):
            time_taken = (target - pair[i][0]) / pair[i][1]
            stack.append(time_taken)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
            
        return len(stack)