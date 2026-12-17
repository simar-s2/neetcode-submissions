class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closed_brackets = {']': '[', '}': '{', ')': '('}

        for c in s:
            if c in closed_brackets:
                if stack and stack[-1] == closed_brackets[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False
                    